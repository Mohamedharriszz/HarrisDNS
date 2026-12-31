# Threat model

## Assets
DNS availability, client privacy, resolver integrity, admin credentials and host resources.

## Threats
Open-recursion abuse, amplification attacks, malicious or compromised upstreams, poisoned or misleading blocklists, admin UI exposure, data leakage through query logs, resource exhaustion and vulnerable container images.

## Controls
Loopback-only published ports; no router forwarding; no public DoT/DoH; least-privilege container settings; image updates; short query-log retention; blocklist review; allowlist and rollback; monitoring before any public launch.

## Residual risk
A local prototype is not independently audited. Container hardening does not replace host security. DNS filtering is not endpoint malware protection.

## Non-goals
No public recursive resolver, guaranteed uptime, anonymity guarantee or certified security claim.
