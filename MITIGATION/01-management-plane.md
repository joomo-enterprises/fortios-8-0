# Management-plane restriction

**Label: MITIGATION.** This does not fix a CVE. It removes the reachability that
makes an authentication bypass or a management-plane bug useful.

## Why

FortiOS admin access is a web application (`httpsd`) plus SSH (`sshd`). The
November 2026 batch includes an sshd authentication bypass (FG-IR-26-269) and a
kernel code-execution bug (CVE-2026-126256). An attacker who cannot reach the
management listener cannot use either against the management plane.

The common failure is not a missing firewall rule; it is a FortiGate whose GUI
is published to the internet "for the remote engineer". Every such device is a
login page that the whole internet can attempt.

## Controls, in order

### 1. Bind admin access to a management interface or VDOM

Put the GUI and SSH on a dedicated management interface, or in a management
VDOM that has no route from the internet. On smaller models, use a dedicated
physical port and a separate management network.

### 2. Strip `http` and `telnet` from `allowaccess`

`allowaccess` decides which protocols an interface answers. Remove plaintext
HTTP and Telnet everywhere; keep `https` and `ssh` only where needed.

```
config system interface
    edit "port1"
        set allowaccess ping https ssh
    next
end
```

### 3. Restrict source addresses with trust hosts

Trust hosts are enforced before authentication. A login attempt from outside
the list is rejected even with valid credentials.

```
config system admin
    edit "admin"
        set trusthost1 10.20.30.0 255.255.255.0
        set trusthost2 192.0.2.10 255.255.255.255
    next
end
```

Use the smallest set that operations can live with. A trust-host list that
contains `0.0.0.0 0.0.0.0` is not a control.

### 4. Require MFA for every admin

```
config system admin
    edit "admin"
        set two-factor enable
    next
end
```

MFA does not save an authentication bypass that skips the credential check, but
it does remove the value of credential stuffing and stolen passwords. Enrol
FortiToken or an external identity provider.

### 5. Move the admin port off 443

This is not a security boundary. It reduces opportunistic scanning noise.

```
config system global
    set admin-sport 8443
    set admin-ssh-port 2222
end
```

If the port change breaks a management integration, revert it; the trust-host
and segmentation controls matter far more.

### 6. Separate FortiManager reachability

FGFM is the FortiGate-to-FortiManager protocol. Restrict it to the manager's
addresses and to the FortiGates that should be managed. Do not expose FGFM to
the internet. CVE-2026-126261 is an FGFM authorisation flaw on FortiManager,
scored 9.0 in sector reporting, and it needs no login.

## Verification

From an external network:

```
curl -k -m 5 https://<public-ip>/    # must time out or refuse
ssh -p <port> <public-ip>            # must time out or refuse
```

From the management network, confirm the GUI loads and the trust-host list is
enforced (a login from a non-listed address must fail before the password
prompt). Check `get system status` for the build and `show system admin` for the
effective trust hosts.

## What this does not do

- It does not patch `httpsd`, `sshd`, or the kernel.
- It does not stop an attacker who is already inside the management network.
- It does not protect a device whose data-plane interface is also its admin
  interface. Fix the design, not just the ACL.