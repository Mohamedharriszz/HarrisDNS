# Operations

## Start and stop
`docker compose up -d` starts the local resolver; `docker compose down` stops it. Keep all port bindings on 127.0.0.1.

## Smoke test
After completing AdGuard setup, run `python scripts/live_dns_check.py`. It requires the `dig` command and a reachable local resolver.

## Performance
Measure repeated query latency for cache-hit and cache-miss cases, record sample size and host conditions, and report median/p95. Do not publish benchmark claims from a single query.

## Incident response
Stop the container if unexpected external traffic or admin access is detected. Preserve minimal relevant logs, rotate credentials, update the image, review configuration and verify loopback bindings before restart.
