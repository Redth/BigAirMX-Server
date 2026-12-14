"""Issue an offline set of playtest invites. Print only the server's SHA-256 allowlist."""
import argparse
import base64
import hashlib
from pathlib import Path
import os
import secrets

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=["create", "hashes", "pin"])
parser.add_argument("directory", type=Path)
parser.add_argument("--host", help="DNS name for the server, required when creating invites")
parser.add_argument("--port", type=int, default=36840)
parser.add_argument("--count", type=int, default=8, choices=range(1, 33))
parser.add_argument("--pin", help="server certificate SHA-256, base64")
args = parser.parse_args()
os.umask(0o077)
if args.action == "create":
    if not (args.host and 1 <= args.port <= 65535 and len(args.host) <= 253 and args.host.isascii()
            and not args.host.replace(".", "").isdigit() and all(
                1 <= len(label) <= 63 and label[0].isalnum() and label[-1].isalnum() and
                all(c.isalnum() or c == "-" for c in label) for label in args.host.split("."))):
        parser.error("Invalid host or port")
    args.directory.mkdir(mode=0o700, parents=True, exist_ok=False)
    for i in range(1, args.count + 1):
        token = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
        with (args.directory / f"rider-{i:02}.bamxinvite").open("x") as f:
            f.write(f"BigAirMX-Invite-1\n{args.host}\n{args.port}\nPENDING\n{token}\n")

if args.action == "pin" and (not args.pin or len(base64.b64decode(args.pin, validate=True)) != 32):
    parser.error("Supply the base64 certificate digest with --pin")

hashes = []
for path in sorted(args.directory.glob("*.bamxinvite")):
    lines = path.read_text().splitlines()
    if len(lines) != 5 or lines[0] != "BigAirMX-Invite-1" or path.is_symlink():
        parser.error("Invalid invite file")
    key = base64.b64decode(lines[4], validate=True)
    if len(key) != 32:
        parser.error("Invalid invite key")
    hashes.append(hashlib.sha256(key).hexdigest())
    if args.action == "pin":
        if lines[3] not in ("PENDING", args.pin):
            parser.error("This invitation already trusts a different server")
        lines[3] = args.pin
        new = path.with_suffix(".bamxinvite.new")
        with new.open("x") as f:
            f.write("\n".join(lines) + "\n")
        new.replace(path)
if not 1 <= len(hashes) <= 32 or len(set(hashes)) != len(hashes):
    parser.error("Expected between 1 and 32 unique playtest invites")
if args.action != "pin":
    print(",".join(hashes))
