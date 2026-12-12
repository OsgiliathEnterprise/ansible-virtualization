"""Role testing files using testinfra."""


def test_vagrant_machine_is_running(host):
    command = r"""vagrant status | grep -Ec 'myvm\s*running'"""
    cmd = host.run(command)
    assert '1' in cmd.stdout


def test_ip_forwarding_is_enabled(host):
    command = r"""
    sysctl net.ipv4.conf.eth0.forwarding | \
    cut -d " " -f 3"""
    with host.sudo():
        cmd = host.run(command)
        assert '1' in cmd.stdout


def test_host_resource_sharing_configured(host):
    with host.sudo():
        overcommit = host.run("sysctl -n vm.overcommit_memory")
        assert overcommit.stdout.strip() == '1'
        slice_conf = host.file(
            "/etc/systemd/system/machine.slice.d/50-resource-sharing.conf"
        )
        assert slice_conf.exists
        assert slice_conf.contains("CPUWeight=50")
        assert slice_conf.contains("IOWeight=50")
        tmpfiles_conf = host.file(
            "/etc/tmpfiles.d/50-virtualization-resource-sharing.conf"
        )
        assert tmpfiles_conf.exists
        assert tmpfiles_conf.contains("madvise")
        assert tmpfiles_conf.contains("halt_poll_ns")
