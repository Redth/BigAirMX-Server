# Big Air MX Server

Host invite-only rides for friends. A server can run Practice, timed laps, Freestyle and races in separate rooms. Each room holds two to eight riders. Room hosts can use codes or show rooms to other invited riders on the same server.

**Private playtest.** This repository contains the deployment kit. The server image and compatible desktop player require separate access from the game team. There is no public image to pull or build here. The MIT license covers the files in this repository. The game, container image and tracks are distributed separately.

## Start a local server

Use Docker Compose v2 or later, Python 3 and a POSIX shell. Obtain the image reference with its SHA-256 digest and sign in to the registry first. Run these commands in this checkout. Use a fresh private directory for each new server.

1. Generate four individual game invites and an environment file. Replace the image placeholder. Use `localhost` for a same-machine test. For remote play, use your server's real DNS name **before the first start**.

   ```sh
   set -eu
   umask 077
   private="$HOME/.bigairmx/first-server"
   mkdir -p "$private"
   host=localhost
   image='REGISTRY/IMAGE@sha256:DIGEST'
   hashes=$(python3 -I invites.py create "$private/invites" --host "$host" --count 4)
   printf 'RIDE_IMAGE=%s\nRIDE_TLS_HOST=%s\nRIDE_INVITE_HASHES=%s\nRIDE_BIND=127.0.0.1\n' \
     "$image" "$host" "$hashes" > "$private/server.env"
   ```

2. Start with TLS and optional UDP for rider positions. Omit the UDP file for TCP only. Keep the same project name and overrides for subsequent operations.

   ```sh
   ride_compose() {
     docker compose -p first-ride --env-file "$private/server.env" \
       -f compose.yaml -f compose.udp.yaml "$@"
   }
   ride_compose config --quiet
   ride_compose up -d --wait
   ride_compose logs ride | grep 'TLS certificate SHA256'
   ```

3. Read the base64 fingerprint immediately following `TLS certificate SHA256` in **your own** server logs. Finish the invites with that value.

   ```sh
   python3 -I invites.py pin "$private/invites" --pin 'BASE64_FINGERPRINT'
   ```

4. Give each player just their own `.bamxinvite` via a private channel. Keep the file in a stable location. Pass `-bigairmx-invite "/path/to/rider-01.bamxinvite"` to a compatible desktop player. In Multiplayer, create a Practice room and share its six-character code with another invited player on this server.

5. Check health with `ride_compose ps`. Stop with `ride_compose down`. Keep the identity volume. A restart ends all rooms.

The example binds to loopback. [Hosting and updates](docs/hosting.md) covers DNS, exposure, revocation and backups. [Race control](docs/race-control.md) adds an optional browser admin and rider portal. [Example variables](.env.example) list the available settings.

In desktop builds with the server picker, choose **Multiplayer → Open invite** to save a server without a launch argument. The game remembers the file location. Choose **Change server** to switch hosts. The [server directory preview](docs/listings.md) has a separate opt-in and approval process.
