"""Generate a local Race Control account list. Redirect stdout to a private Compose environment file."""
import argparse
import getpass
import hashlib
import re
import secrets
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--admin", action="append", required=True, metavar="NAME")
parser.add_argument("--rider", action="append", default=[], metavar="NAME")
args = parser.parse_args()
names = args.admin + args.rider
if len(names) > 128 or len(set(names)) != len(names) or any(not re.fullmatch("[a-z0-9_-]{1,32}", n) for n in names):
    parser.error("Use up to 128 unique lowercase names of 1–32 letters, digits, underscores or dashes")

rows = []
for name in names:
    if sys.stdin.isatty():
        password = getpass.getpass(f"New local password for {name}: ")
        if password != getpass.getpass("Repeat password: "):
            parser.error("Passwords did not match")
    else:
        password = sys.stdin.readline().rstrip("\r\n")
    if len(password) < 12 or len(password.encode("utf-16-le")) > 512:
        parser.error("Use a password between 12 and 256 characters")
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
    role = "admin" if name in args.admin else "rider"
    rows.append(f"{name}:{role}:{salt.hex()}:{digest.hex()}")
print("RIDE_WEB_ACCOUNTS=" + ",".join(rows))
