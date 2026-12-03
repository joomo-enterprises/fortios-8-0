# Verification checklist — after the mitigation or upgrade

**Label: MITIGATION.** Keep the output. An unverified change is a claim, not a
control.

## A. Before the change

- [ ] Device model, serial, branch, and build recorded.
- [ ] Configuration exported and stored where the team can reach it.
- [ ] Secret-handling choice documented (password or irreversible masking).
- [ ] Out-of-band console available for management-plane changes.
- [ ] Rollback owner and window agreed.
- [ ] Enabled roles listed: proxy, ZTNA, SSL-VPN, OSPF, FGFM, Gopher.

## B. After the change

### Version

```
get system status
```

- [ ] Branch and build match the intended target.
- [ ] The build is on the fixed side of every CVE that matters to this device
      (see `03-upgrade-matrix.md`).
- [ ] HA partner reports the same build (if HA).

### Management plane

```
show system interface | grep -E "edit |allowaccess"
show system admin | grep -E "edit |trusthost|two-factor"
```

- [ ] No interface lists `http` or `telnet`.
- [ ] The GUI/SSH listener is reachable only from the management network.
- [ ] Every admin has trust hosts and MFA.
- [ ] An external `curl`/`ssh` attempt times out or is refused.

### Proxy and ZTNA

```
show web-proxy explicit
show firewall access-proxy
```

- [ ] Proxy status is disabled if unused; `socks` is disabled.
- [ ] No interface lists `explicit-web-proxy` unless intended.
- [ ] ZTNA objects are removed if unused, or restricted and monitored if used.
- [ ] No unintended listener is reachable from the internet.

### SSL-VPN

```
show vpn ssl settings
```

- [ ] Status is disabled if unused; if used, MFA is enforced and the portal is
      restricted to the intended interface.

### Kernel workaround

```
show system session-helper
show firewall policy | grep -i 135
```

- [ ] The DCE-RPC helper (port 135) is removed, or no policy permits TCP/135
      from untrusted zones.

### Detection

```
diagnose debug crashlog read
diagnose sys top-summary
```

- [ ] Crash log is empty or shows no new WAD aborts since the change.
- [ ] Log forwarding to FortiAnalyzer/syslog is working.
- [ ] The Suricata rules (if used) are in alert mode and producing expected
      baseline noise, not a flood.

### Business traffic

- [ ] VPN tunnels are up.
- [ ] SD-WAN rules and SLA probes are healthy.
- [ ] Proxy policies (if retained) still authenticate and filter.
- [ ] Logs arrive at the collector.
- [ ] No new deny logs caused by the hardening policy.

## C. Evidence to keep

- `get system status` output per device.
- The exported configuration and its hash.
- The audit CSV from `06-audit-readonly.sh`.
- A screenshot or text capture of the external reachability test.
- The change ticket, window, and rollback result.

## D. What would make this fail

- A device that was not in the inventory.
- A build that is fixed for one CVE but not the one that matters.
- A trust-host list containing `0.0.0.0 0.0.0.0`.
- A proxy listener left on "temporarily" after the pilot.
- A 7.0 device treated as patched because no scanner flagged it.

If any of these is true, the mitigation is not complete.