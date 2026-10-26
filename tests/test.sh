#!/bin/sh
set -u
umask 077
mkdir -p /logs/verifier
chmod 0700 /logs/verifier
printf '0\n' > /logs/verifier/reward.txt
relax() {
  chmod 0755 /logs/verifier 2>/dev/null || true
  chmod 0644 /logs/verifier/reward.txt /logs/verifier/ctrf.json 2>/dev/null || true
}
trap relax EXIT
if [ -f /app/duplex.py ]; then
  chown 0:0 /app/duplex.py 2>/dev/null || true
  chmod 0555 /app/duplex.py 2>/dev/null || true
fi
cd /tests
if python3 -m pytest -x -q /tests/test_sealed.py --ctrf /logs/verifier/ctrf.json; then
  printf '1\n' > /logs/verifier/reward.txt
else
  printf '0\n' > /logs/verifier/reward.txt
fi
if [ ! -f /logs/verifier/ctrf.json ]; then
  printf '%s\n' '{"reportFormat":"CTRF","specVersion":"0.0.0","generatedBy":"pytest","results":{"tool":{"name":"pytest"},"summary":{"tests":1,"passed":0,"failed":1,"skipped":0,"pending":0,"other":0,"start":0,"stop":0},"tests":[{"name":"verifier-startup","status":"failed","duration":0,"message":"pytest did not produce a CTRF report"}]}}' > /logs/verifier/ctrf.json
fi
exit 0
