Virtualization
=========


* Galaxy: [![Ansible Galaxy](https://img.shields.io/badge/galaxy-tcharl.ansible_virtualization-660198.svg?style=flat)](https://galaxy.ansible.com/tcharl/ansible_virtualization)
* Lint & requirements: ![Molecule](https://github.com/OsgiliathEnterprise/ansible-virtualization/workflows/Molecule/badge.svg)
* Tests: [![Build Status](https://travis-ci.com/OsgiliathEnterprise/ansible-virtualization.svg?branch=master)](https://travis-ci.com/OsgiliathEnterprise/ansible-virtualization)
* Chat: [![Join the chat at https://gitter.im/OsgiliathEnterprise/platform](https://badges.gitter.im/OsgiliathEnterprise/platform.svg)](https://gitter.im/OsgiliathEnterprise/platform?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge&utm_content=badge)


Configure virtualization on the host.
It's a simple wrapper over the community-provided [libvirt role](https://github.com/stackhpc/ansible-role-libvirt-host)

Requirements
------------

executing `.configure` will download requirements for the role

Role Variables
--------------

Same as the one of the [original role](https://github.com/stackhpc/ansible-role-libvirt-host)

IMPORTANT: you have to add `zone: libvirt` (it's the default) to your `libvirt_host_networks` network entries to be compatible with this role. 

Host kernel overcommit (`virtualization_vm_overcommit_memory: '1'`) is configured in `tasks/main.yml`, while libvirt/KVM host resource-sharing tunables (`libvirt_host_resource_sharing_enabled`, `libvirt_host_enable_ksm`, `libvirt_host_ksm_*`, `libvirt_host_thp_*`, `libvirt_host_kvm_halt_poll_ns`, `libvirt_host_machine_slice_*`, `libvirt_host_pool_btrfs_nocow`) are managed directly by `tcharl.ansible_role_libvirt_host`.

Dependencies
------------

The [original role](https://github.com/stackhpc/ansible-role-libvirt-host) Thanks stack HPC as well as the [LVM one](https://github.com/OsgiliathEnterprise/ansible-volumes)  

Example Playbook
----------------

Including an example of how to use your role (for instance, with variables passed in as parameters) is always nice for users too:

    - hosts: servers
      roles:
         - { role: username.rolename, x: 42 }

License
-------

[Apache-2](https://www.apache.org/licenses/LICENSE-2.0)

Author Information
------------------

* Twitter [@tcharl](https://twitter.com/Tcharl)
* Github [@tcharl](https://github.com/Tcharl)
* LinkedIn [Charlie Mordant](https://www.linkedin.com/in/charlie-mordant-51796a97/)
