# Detection — proxy crashes, exploitation attempts, post-exploitation

**Label: HEURISTIC.** None of this is a CVE signature. A stack overflow in a C
parser has no reliable network fingerprint, and an authentication bypass that
succeeds looks like a login.

The purpose is to shorten dwell time, not to replace the upgrade.

## 1. Crash telemetry (highest value)

WAD crashes are the documented minimum outcome of CVE-2026-126258. A burst on
one device is the signal.

On the FortiGate:

```
diagnose debug crashlog read
diagnose sys top-summary
get system performance status
get system ha status
```

Look for:

- `wad` process restarts, signal 6 (SIGABRT), or `stack smashing detected`;
- proxy or ZTNA sessions dropping simultaneously with no network event;
- HA failovers that correlate with proxy traffic;
- memory growth or Conserve Mode following a proxy event.

Export crash logs to FortiAnalyzer or syslog. A crash log that exists only on
the device is lost on the next reboot.

## 2. Log correlation

FortiOS event logs do not use one universal ID for "WAD crashed" across builds.
Search by subsystem and message text rather than inventing a log ID:

- subsystem `wad` or process name `wad`;
- severity warning/error/critical around the event;
- messages containing `crash`, `signal`, `abort`, `restart`, `stack`;
- HA events in the same window.

In FortiAnalyzer, build a query on `devid`, `logdesc`, and `msg` containing
those terms, then baseline the normal restart rate. A device that never restarts
WAD and suddenly restarts it three times in a minute is the signal.

## 3. Configuration-change signals

Post-exploitation on a FortiGate is administrative. Alert on the change:

- new or modified `system admin` accounts, especially without MFA;
- new SSL-VPN or ZTNA users and portals;
- new firewall policies, especially any/any or inbound from untrusted zones;
- changed IPsec pre-shared keys or VPN credentials;
- configuration exports (`execute export config`, legacy `execute backup`);
- new API tokens or admin profiles;
- changes to `allowaccess`, trust hosts, or the admin port.

Baseline the administrator login sources. An sshd auth bypass (FG-IR-26-269)
produces a successful login from an address that has never logged in before —
which looks exactly like a new administrator unless the source is baselined.

## 4. Routing signals

For CVE-2026-126253, the observable is OSPF behaviour:

- new or flapping OSPF neighbours on a firewall that should not be routing;
- LSA churn from an unexpected router ID;
- route changes that move traffic toward a segment the operator did not intend;
- adjacency attempts from outside the expected segment.

```
get router info ospf neighbor
get router info ospf database
diagnose ip router ospf all
```

## 5. Network heuristics

`07-suricata.rules` contains example rules for:

- oversized HTTP request lines to explicit-proxy ports;
- control characters in the request line;
- high-rate connection attempts to a proxy port from a single source.

These catch crude fuzzing and floods. They will not catch a carefully sized
overflow, and they will produce false positives on legitimate long URLs. Tune
the thresholds to the environment and run them in alert mode first.

## 6. What is silent

- A successful authentication bypass leaves a successful login.
- A kernel memory corruption that is exploited for code execution may leave no
  crash at all.
- A configuration change made with stolen admin credentials looks legitimate.

Detection is therefore a complement to segmentation and upgrades, not a
substitute. The device that cannot be reached is safer than the device that is
watched.