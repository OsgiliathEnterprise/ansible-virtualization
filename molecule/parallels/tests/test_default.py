"""Role testing files using testinfra."""


def test_ip_forwarding_is_enabled(host):
    with host.sudo():
        cmd = host.run("sysctl -n net.ipv4.ip_forward")
        assert cmd.stdout.strip() == '1'


def test_libvirt_pools_and_network_active(host):
    with host.sudo():
        pools = host.run("virsh pool-list --all")
        assert pools.rc == 0
        assert "default" in pools.stdout
        assert "libvirt_vg" in pools.stdout
        assert "active" in pools.stdout
        nets = host.run("virsh net-list --all")
        assert nets.rc == 0
        assert "default" in nets.stdout
        assert "active" in nets.stdout


def test_host_resource_sharing_live(host):
    with host.sudo():
        overcommit = host.run("sysctl -n vm.overcommit_memory")
        assert overcommit.stdout.strip() == '1'

        slice_conf = host.file(
            "/etc/systemd/system/machine.slice.d/50-resource-sharing.conf"
        )
        assert slice_conf.exists
        assert slice_conf.contains("CPUWeight=50")
        assert slice_conf.contains("IOWeight=50")

        slice_live = host.run(
            "systemctl show machine.slice -p CPUWeight -p IOWeight"
        )
        assert "CPUWeight=50" in slice_live.stdout
        assert "IOWeight=50" in slice_live.stdout

        thp_enabled = host.file(
            "/sys/kernel/mm/transparent_hugepage/enabled"
        )
        if thp_enabled.exists:
            assert "[madvise]" in thp_enabled.content_string

        thp_defrag = host.file(
            "/sys/kernel/mm/transparent_hugepage/defrag"
        )
        if thp_defrag.exists:
            assert "[madvise]" in thp_defrag.content_string

        ksm_sysfs = host.file("/sys/kernel/mm/ksm")
        if ksm_sysfs.exists:
            ksmtuned_conf = host.file("/etc/ksmtuned.conf")
            assert ksmtuned_conf.exists
            assert ksmtuned_conf.contains("KSM_THRES_COEF=50")
            assert ksmtuned_conf.contains("KSM_SLEEP_MSEC=20")
            assert host.service("ksmtuned").is_enabled
            is_virt = host.run("systemd-detect-virt --quiet").rc == 0
            if not is_virt:
                assert host.service("ksmtuned").is_running

        fstype = host.run(
            "stat -f -c %T /var/lib/libvirt/images"
        ).stdout.strip()
        if fstype == "btrfs":
            attrs = host.run("lsattr -d /var/lib/libvirt/images").stdout
            assert "C" in attrs.split()[0]
