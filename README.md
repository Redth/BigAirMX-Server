# Big Air MX Server

Host public or invite-only rides. A server can run Practice, timed laps, Freestyle and races in separate rooms. Each room holds two to eight riders. Room hosts can use codes or show rooms to other riders on the same server.

**Private playtest.** This repository contains the deployment kit. The server image and compatible desktop player require separate access from the game team. There is no public image to pull or build here. The MIT license covers the files in this repository. The game, container image and tracks are distributed separately.

## Public access

New TLS servers default to invite-only. On a compatible image, sign in to **Race control** as admin and open **Game access → Allow public access**. Confirm to allow anyone with the server address to connect, create rooms and ride. Public access uses server bandwidth and capacity. The server limits guest connections to 16. A guest has no persistent rider identity. Removing a guest disconnects that session and they can reconnect.

- For a listed server, select **Multiplayer → Browse directory → Join as guest** in a compatible game. Listing is a separate opt-in.
- For an unlisted server, copy the complete `bamx://` address from Game access or the public startup log. Paste it into Multiplayer and choose **Add server**. The address contains the hostname, port and TLS certificate fingerprint. Share it through a trusted channel. Replace saved addresses after a certificate change.
- Invites still work. Use your matching invitation to claim a web reservation. Guests can join a private room with its code after the owner joins. Race control still requires a separate web key.
- **Require invites** disconnects all guests immediately. Invited riders can stay. Revoking a rider's invitation alone still allows them to return as a guest while public access is on.

For a new server without a web console, set `RIDE_PUBLIC=1` in the Compose environment file before starting it. A public-only server can omit `RIDE_INVITE_HASHES`. Keep `RIDE_TLS_HOST`, the private image reference and the identity volume. The Docker host binding and firewall still determine reachability. Race control saves changes in the identity volume and they take precedence over the environment on restart. With no invites configured, switching off guests leaves access closed until an admin reopens it or you configure invitations.

## Start an invite-only local server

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

In desktop builds with the server picker, choose **Multiplayer → Open invite** to save a server without a launch argument. The game remembers the file location. Choose **Change server** to switch hosts. The [server directory](docs/listings.md) has a separate opt-in and approval process.
