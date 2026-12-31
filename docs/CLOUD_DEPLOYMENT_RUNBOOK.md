# Cloud deployment runbook (Android-first)

This runbook is deliberately gated. Do not open public DNS ports before the security gate.

## 1. Account and billing
1. Open https://www.oracle.com/cloud/free/ in the phone browser.
2. If creating an account, select the home region carefully; Always Free compute must be provisioned in the tenancy home region.
3. Complete provider identity verification yourself. Never send card data, OTPs, passwords, SSH private keys or recovery codes in chat.
4. Do not switch to a paid account or accept paid resources for this project.
5. In the OCI Console, verify the VM shape, boot volume and every network resource display Always Free eligibility and the estimated cost is zero. Stop if any line item is chargeable or ambiguous.

## 2. Provisioning target
- Start with a small supported Always Free eligible VM.
- Use a public subnet only if necessary; assign a public IP only after reviewing network exposure.
- Use SSH keys generated and stored securely by the owner.
- Allow SSH only from the owner's current public IP. Never use 0.0.0.0/0 for SSH.
- Do not open UDP/TCP 53, TCP 443 or TCP 853 at this stage.
- Keep a firewall default-deny inbound policy.

## 3. Host preparation
- Apply OS security updates.
- Install Docker Engine and the Compose plugin from official repositories.
- Create a dedicated non-root deployment user.
- Configure host firewall default deny inbound; allow established traffic and SSH only from the owner's IP.
- Enable automatic security updates where supported.
- Deploy from the HarrisDNS repository after reviewing the compose file and image provenance.

## 4. Resolver setup
- Keep the AdGuard Home admin UI bound to localhost or a private management tunnel.
- Set a unique strong admin password.
- Configure a reputable encrypted upstream, bootstrap resolution and short/minimal query-log retention.
- Enable DNS rate limiting and refuse ANY queries.
- Keep recursion limited to explicitly authorized client IPs/networks.
- Do not expose an unrestricted recursive resolver.

## 5. Controlled external validation
Only after the controls above are verified:
- Add UDP 53 and TCP 53 ingress for the test client IP only.
- Test A, AAAA, MX, TCP fallback, timeout behavior, allowed and blocked domains.
- Confirm unauthorized source IPs are refused.
- Inspect firewall counters and AdGuard logs.
- Remove test ingress when testing ends.

## 6. Encrypted DNS (later gate)
DoH requires a domain and valid TLS certificate and is served over HTTPS. DoT requires valid TLS and TCP 853. Do not publish either until certificate renewal, hostname validation, client authorization/rate limits and monitoring are tested. Never expose the admin panel publicly.

## 7. Stop / rollback
- Close DNS ingress in the cloud security list and host firewall immediately if unexpected traffic, abuse, unexpected billing or exposed admin access is detected.
- Stop the container/VM if needed.
- Preserve only minimal incident evidence, rotate credentials and review access logs.
- Delete any accidental paid resources immediately after confirming dependencies are not needed.

## 8. Current status
This is a procedural runbook only. No OCI account, VM, public IP, DNS hostname, TLS certificate or public resolver has been provisioned.
