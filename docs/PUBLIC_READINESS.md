# Public readiness

**Status: NOT READY — no public endpoint is deployed.**

Before public launch, require:
- DNS-capable host with stable public IPv4/IPv6 and permitted UDP/TCP 53.
- Domain ownership and valid TLS for DoT/DoH.
- Firewall rules, rate limiting, abuse response and DDoS mitigation.
- Explicit recursion policy; never expose an unrestricted open resolver.
- Monitoring, alerting, backups, patching and incident response.
- Published privacy policy and minimal query-log retention.
- Independent external security and open-resolver tests.

A free static website host is not a DNS server. Do not claim public availability until live checks pass.
