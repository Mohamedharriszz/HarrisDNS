# Cloud hosting decision — Stage 7

**Decision date:** 2026-12-31  
**Status:** Feasibility review complete; no cloud account or server provisioned.

## Requirements for HarrisDNS
A real DNS resolver needs a continuously running host that can bind UDP and TCP port 53. Optional encrypted DNS requires TLS and a hostname (DoH over HTTPS/TCP 443; DoT over TCP 853). The host must allow inbound traffic on the required protocols, persistent storage, firewall controls, monitoring, patching and abuse handling.

## Options reviewed

| Platform | Free offer / capability | Decision |
|---|---|---|
| Render Free Web Service | Designed for HTTP/web apps; free services sleep after 15 minutes idle and are not production-grade. The web-service ingress contract is HTTP on a configured port, not arbitrary UDP/TCP DNS ingress. | Reject for DNS server hosting. Suitable for a dashboard/API only. |
| Google Cloud Free Tier | One e2-micro VM per month, but only in selected US regions; includes just 1 GB/month outbound transfer in the listed free tier. This is not a practical low-latency India public resolver and egress can create charges. | Not selected. |
| Oracle Cloud Always Free | Always Free compute includes up to two E2.1.Micro VMs or an Ampere A1 allowance equivalent to 2 OCPUs and 12 GB memory, subject to home-region availability and resource limits. Public IPs and VCN security rules can support a real VM. Idle instances may be reclaimed. | Best candidate for a controlled proof of concept, not a guaranteed production host. |

## Selected path
Use an Oracle Cloud Always Free eligible VM only if the account console explicitly marks the selected compute and storage resources as **Always Free eligible**. Start with a private/allowlisted resolver and no public recursion. Keep all security-list and host-firewall rules closed except SSH from the owner's current IP during initial provisioning. Add DNS ingress only after access controls, rate limits, monitoring and an abuse response plan are verified.

## Cost and account caveats
- Oracle's signup commonly requires a phone number and payment card for identity verification. Signup is an external user action; no card details should be shared in chat.
- Do not upgrade to Pay As You Go or create paid resources for this project.
- Do not provision any resource unless the console labels it Always Free eligible and the estimated monthly cost is zero.
- Always Free capacity can be unavailable in the home region. Oracle documents that idle compute instances can be reclaimed.
- Public IPv4, outbound traffic, backups, storage beyond allowance, load balancers, DNS zones and other ancillary services may have separate pricing. Confirm the console cost estimate before creating anything.
- A free-tier VM is a lab host, not an uptime or production SLA.

## Why not deploy on Render
Render Free Web Services are intended for HTTP web apps and can spin down when idle; they do not provide the arbitrary UDP/TCP port exposure required for classic DNS on port 53. A Render web service cannot be represented as a working recursive DNS endpoint just because its HTTP dashboard is reachable.

## Release gate
No public endpoint will be announced until:
1. A suitable always-on DNS-capable host is provisioned within a confirmed zero-cost allowance.
2. AdGuard Home is configured and hardened with a non-default admin credential.
3. Recursive access is restricted to an explicitly approved client set for the initial trial.
4. UDP and TCP DNS tests pass from an external network.
5. DoH/DoT are separately configured with valid TLS if offered.
6. External open-resolver, amplification, rate-limit and firewall checks pass.
7. Monitoring, backups, update cadence, privacy notice and incident response are in place.
8. A final billing review confirms zero incurred and projected cost.

## References
- Oracle Always Free resources: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- Oracle Free Tier overview and signup caveats: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm
- Oracle public IP requirements: https://docs.oracle.com/en-us/iaas/Content/Security/Reference/configuration_tasks.htm
- Render Free services: https://render.com/docs/free
- Render Web Services: https://render.com/docs/web-services
- Google Cloud Free Tier: https://docs.cloud.google.com/free/docs/free-cloud-features
