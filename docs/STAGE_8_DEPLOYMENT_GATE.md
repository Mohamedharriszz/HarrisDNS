# Stage 8 deployment gate checklist

**Current decision: BLOCKED — owner-side cloud account verification and a real runtime are not available in this workspace.** This document is a preflight checklist, not evidence that a VM or DNS endpoint exists.

## A. Source and image provenance

- [x] Use the official AdGuard Home container image.
- [x] Pin a stable release tag and immutable multi-platform OCI index digest instead of the mutable `latest` tag.
- [ ] Before each upgrade, review upstream release notes and security advisories.
- [x] Record the selected upstream multi-platform index digest; verify the pulled platform-specific child manifest on the target host.
- [ ] Test upgrades against a backup before production rollout.

The Compose file currently pins `adguard/adguardhome:v1.0.3`. The upstream Docker Hub tag listing identifies v1.0.3 as the current stable release at the time this decision was made; the beta tag is intentionally not selected. Re-check the upstream tag listing before a future deployment or upgrade:
- https://hub.docker.com/r/adguard/adguardhome/tags

## B. Repository and container safety

- [x] DNS TCP/UDP host ports bind to loopback only.
- [x] Admin/setup ports bind to loopback only.
- [x] No public DoT/DoH ports are published.
- [x] Drop all Linux capabilities, then add only `NET_BIND_SERVICE`.
- [x] Enable `no-new-privileges`.
- [x] Runtime configuration and work data are persisted in ignored local directories.
- [x] CI checks these invariants to prevent accidental public exposure.
- [ ] Verify the host firewall independently; Compose loopback bindings do not replace host/cloud firewall rules.

## C. Cloud account and cost gate

- [ ] Owner completes provider identity verification directly.
- [ ] Confirm the tenancy home region has capacity.
- [ ] Confirm every selected compute, storage, IP and network resource is explicitly Always Free eligible.
- [ ] Confirm the provider cost estimate is zero before creating resources.
- [ ] Do not enable paid upgrade, paid support or chargeable resources for this project.
- [ ] Owner creates and securely stores an SSH key pair; only the public key is installed on the VM.

**Stop condition:** if cost, capacity, account eligibility or resource pricing is unclear, do not provision.

## D. Host and resolver hardening

- [ ] Supported OS, security updates and automatic patching.
- [ ] Dedicated non-root deployment account.
- [ ] Default-deny inbound firewall.
- [ ] SSH restricted to the owner's current IP; no world-open SSH.
- [ ] Admin UI private/local access only.
- [ ] Strong unique admin credential stored outside the repository.
- [ ] Encrypted upstream resolvers configured and verified.
- [ ] Explicit client allowlist configured before any external DNS ingress.
- [ ] DNS rate limiting and ANY refusal configured and tested.
- [ ] Minimal query logging and short retention configured.
- [ ] Backups and restore test completed.

AdGuard Home documents rate limiting and ANY refusal as relevant DNS abuse mitigations. Its documentation also notes that the rate-limit settings described there apply to plain DNS over UDP, so they must not be treated as complete TCP or application-layer abuse protection:
https://github.com/AdguardTeam/KnowledgeBaseDNS/blob/master/docs/adguard-home/configuration.md

## E. Controlled external test gate

Only after sections A-D are evidenced:
- [ ] Temporarily allow UDP 53 and TCP 53 from one explicitly authorized test client IP.
- [ ] Verify A and AAAA answers.
- [ ] Verify TCP DNS behavior and fallback.
- [ ] Verify unauthorized source IPs cannot query the resolver.
- [ ] Verify the admin UI is not externally reachable.
- [ ] Verify no open-recursion behavior from an unrelated external network.
- [ ] Review logs, firewall counters and provider network metrics.
- [ ] Remove temporary test ingress after validation.

## F. Release decision

A public release remains **NOT READY** until all required checks above are evidenced and an independent external open-resolver test passes. No unrestricted public recursive DNS service is permitted by this project plan.
