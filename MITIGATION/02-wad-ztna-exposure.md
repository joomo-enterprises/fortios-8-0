# WAD, ZTNA and SSL-VPN exposure

**Label: MITIGATION.** The defects remain in the firmware. This document removes
the listeners that make them reachable.

## Why these daemons

- **WAD** parses HTTP and HTTPS for the explicit proxy and the ZTNA access
  proxy. CVE-2026-126258 is a pre-authentication stack overflow in that parser.
  FG-IR-26-161 is a WAD code-execution bug under Kerberos + SOCKS (7.6.x).
- **SSL-VPN** terminates remote access on the appliance. Fortinet lists
  "disable SSL-VPN" as a workaround for the kernel bug CVE-2026-126256.
- **DCE-RPC session helper** is the other documented workaround path for
  CVE-2026-126256: disable the helper, or ensure no policy permits TCP/135.

The highest-value action in the whole bundle is not a purchase. It is turning
off the daemons nobody uses.

## 1. Decide whether the explicit proxy is needed

Ask three questions:

1. Do any browsers or PAC files point at this FortiGate as a proxy?
2. Do any proxy policies exist for explicit web traffic?
3. Is the proxy only enabled because a pilot in the past left it on?

If the answer to (1) and (2) is no, disable it.

```
config web-proxy explicit
    set status disable
    set socks disable
end
```

Then remove the service from every interface that offered it:

```
config system interface
    edit "port2"
        unset explicit-web-proxy
    next
end
```

If the proxy is required, restrict the listening interface to an internal
segment, require authentication, and do not publish the proxy port to the
internet. The default explicit HTTP port is **8080**; do not assume that is the
only port in use — check the configuration.

## 2. Decide whether ZTNA is needed

ZTNA is configured through access-proxy objects and the policies that reference
them. Do not delete objects blindly; remove the policy references first, then
the object.

```
show firewall access-proxy
show firewall access-proxy-virtual-host
show firewall policy | grep -i access-proxy
```

If ZTNA is not in use, remove the objects and their policies. If it is in use:

- publish the access proxy only on the intended interface;
- restrict source addresses to the expected user populations where possible;
- put it behind the same monitoring and rate limiting as the VPN;
- patch to 8.0.2+ (or 7.6.8+/7.4.13+/7.2.14+) as the actual fix.

## 3. Disable unused SSL-VPN

SSL-VPN is legacy in estates that have moved to ZTNA or an SD-WAN overlay.
Where it is unused:

```
config vpn ssl settings
    set status disable
end
```

If it is used, restrict the portal to the intended interface, require MFA, and
treat the portal as an internet-facing application that needs its own patch
cadence. Fortinet's kernel advisory lists disabling SSL-VPN as a workaround, not
as a fix.

## 4. Remove the DCE-RPC session helper

The kernel advisory's workaround is to disable the DCE-RPC session helper or
block TCP/135. List the helpers first; IDs differ by build.

```
show system session-helper
```

Find the entry whose port is 135 (DCE-RPC), then delete it by ID:

```
config system session-helper
    delete <id>
end
```

Also confirm no firewall policy permits TCP/135 from untrusted zones. If a
policy exists for a legitimate business reason, restrict it to the specific
servers that need it.

## 5. Kerberos and SOCKS

The 7.6 WAD code-execution bug (FG-IR-26-161) requires the explicit proxy to use
Kerberos authentication **and** SOCKS. If both are enabled and not required,
disable SOCKS and move the proxy authentication scheme off Kerberos:

```
config web-proxy explicit
    set socks disable
end
```

Then review `config authentication rule` and `config authentication scheme` for
Kerberos-backed proxy auth.

## Verification

```
get system status
show web-proxy explicit
show vpn ssl settings
show system session-helper
diagnose sys top-summary
```

Confirm the proxy status is disabled, the interfaces no longer list
`explicit-web-proxy`, SSL-VPN is disabled where intended, and the DCE-RPC helper
is gone. Check that business traffic still flows and that no policy depended on
the removed helper.

## What this does not do

- It does not patch WAD, the kernel, or the VPN daemon.
- It does not protect a proxy that is genuinely required and internet-facing.
  For that deployment, the vendor fix is the only remediation.
- It does not remove the need to monitor for crashes and configuration changes.