"""Provision independent web keys beside a private invite set. Only digests go to stdout."""
import base64
import hashlib
import os
from pathlib import Path
import secrets
import sys

if len(sys.argv) != 3:
    raise SystemExit("Usage: web-keys.py INVITE_DIRECTORY NEW_PRIVATE_DIRECTORY")
os.umask(0o077)
source, target = map(Path, sys.argv[1:])
paths = sorted(source.glob('*.bamxinvite'))
if not 1 <= len(paths) <= 32:
    raise SystemExit("Expected 1–32 rider invites")
target.mkdir(mode=0o700, parents=True, exist_ok=False)


def issue(name):
    key = secrets.token_urlsafe(32)
    with (target / (name + '.ridekey')).open('x') as file:
        file.write(key + '\n')
    return hashlib.sha256(key.encode()).hexdigest()


riders = []
for path in paths:
    lines = path.read_text().splitlines()
    if len(lines) != 5 or lines[0] != 'BigAirMX-Invite-1' or path.is_symlink():
        raise SystemExit("Expected original game invites")
    token = base64.b64decode(lines[4], validate=True)
    if len(token) != 32:
        raise SystemExit("Bad invite")
    riders.append(issue(path.stem) + ':' + hashlib.sha256(token).hexdigest())
print('RIDE_WEB_ADMIN=' + issue('admin'))
print('RIDE_WEB_RIDERS=' + ','.join(riders))
