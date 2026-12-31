# HarrisDNS

A privacy-conscious, filter-capable DNS resolver prototype. The initial release is a **local-only lab** built around the official AdGuard Home container image, pinned to stable release `v1.0.3` by its multi-platform OCI image digest.

> **Not a public DNS service yet.** No public resolver endpoint, hostname, uptime, or security certification is claimed. Compose binds published ports to 127.0.0.1 only.

## Architecture
Client -> local AdGuard Home -> configured upstream recursive resolver.

## Local quick start
Requires Docker Engine/Desktop:
```bash
docker compose up -d
```
Open http://127.0.0.1:3000 for setup; after setup use http://127.0.0.1:3001. DNS is published only on 127.0.0.1:5353 TCP/UDP.

## Safety
- Do not change loopback bindings or forward router ports.
- No public open recursion, DoT or DoH endpoint is configured.
- Set short query-log retention.
- Review blocklists and maintain an allowlist.
- Public service requires a stable DNS-capable host, domain, TLS, firewall, abuse protection, monitoring and operations.
- Review upstream release notes and security advisories before changing the pinned container version.

## Validation
```bash
python -m unittest discover -s tests -v
python scripts/live_dns_check.py
```
The live check requires Docker and dig. `tests/acceptance.rattle` is a human-readable Rattle-style test contract, not an executable Rattle runner.

## Status
Static safety tests run in GitHub Actions. Live DNS and performance validation remain pending until a DNS runtime is available. Public deployment is NOT READY.

## Cloud hosting decision
Stage 7 feasibility review is documented in [the hosting decision](docs/CLOUD_HOSTING_DECISION.md) and [Android-first deployment runbook](docs/CLOUD_DEPLOYMENT_RUNBOOK.md). Stage 8 security gates are documented in [the deployment gate checklist](docs/STAGE_8_DEPLOYMENT_GATE.md). Oracle Cloud Always Free is the best candidate for a controlled VM proof of concept, but it requires owner-side account verification and home-region capacity; free-tier capacity can be reclaimed and is not an uptime SLA. Render Free Web Services are HTTP-oriented and unsuitable for arbitrary DNS UDP/TCP ingress. No VM or public DNS endpoint has been provisioned. Do not expose an unrestricted recursive resolver.
