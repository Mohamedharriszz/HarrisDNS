#!/usr/bin/env python3
"""Optional live DNS smoke test; requires dig and a running local HarrisDNS."""
import shutil
import subprocess
import sys

if not shutil.which("dig"):
    sys.exit("dig is not installed; live DNS check skipped.")
cmd = ["dig", "+time=3", "+tries=1", "@127.0.0.1", "-p", "5353", "example.org", "A"]
result = subprocess.run(cmd, text=True, capture_output=True)
print(result.stdout)
if result.returncode:
    print(result.stderr, file=sys.stderr)
    sys.exit(result.returncode)
if "status: NOERROR" not in result.stdout:
    sys.exit("DNS query did not return NOERROR.")
print("PASS: local DNS query returned NOERROR.")
