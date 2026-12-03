# RKE2 Notes
1. `curl -sfL https://get.rke2.io | sh -` then `systemctl enable --now rke2-server`
2. Join agents with `server:` + `token:` in `/etc/rancher/rke2/config.yaml`
3. Use `profile: cis` for hardened defaults; back up etcd snapshots off-node.
4. Upgrade one node at a time (cordon/drain), servers first, then agents.
