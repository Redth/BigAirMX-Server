# Hosting and updates

## Reachability

Choose a DNS hostname under your control and point it at your game host. Use direct DNS for the game connection. A normal HTTP proxy cannot carry this protocol. Use the same hostname for the invitations and `RIDE_TLS_HOST`. The first start creates a server identity bound to that name.

The base stack publishes TCP 36840 on host loopback. The UDP override adds UDP 36840 on the same address. To allow remote riders, set `RIDE_BIND` to the intended host interface in the private environment file and allow those game ports in the relevant host and provider firewalls. Binding to `0.0.0.0` publishes on all IPv4 interfaces. Limit access to intended players where possible. Public sockets consume resources before authentication. Keep Race control on loopback.

Run the same Compose command with `up -d --wait` after a configuration change. Check the listener addresses using `ps`, then verify from a different network with a dedicated test invite. UDP affects remote rider positions only. The reliable stream handles admission, input, timing, results and ground. The client can fall back to TCP.

## Operations

- The sample limits one container to one CPU, 768 MiB of RAM and 256 processes. Measure actual load before increasing concurrency. Room state lives in memory. Wait until riders leave before restarting.
- Protect and back up the identity volume and private directory. Keep the same Compose project name, hostname and volume across updates. Never commit invites, keys, environment files or backups. Do not use `down -v` on an identity you want to keep.
- Check the certificate expiry in startup logs. Plan a new identity and fresh invites before expiry or hostname changes. Use a fresh project and volume, stop the old instance before reusing its ports, verify the new pin and redistribute fresh credentials. The pin helper refuses to replace an existing different pin.
- To revoke an invitation, move that rider's invite out of the private invites directory. Recompute `RIDE_INVITE_HASHES` with `python3 -I invites.py hashes "$private/invites"`, update the private environment file and recreate the service. Keep a valid invite for private access. On a public server anyone can still reconnect as a guest. Remove obsolete web mappings too. To revoke all access immediately, stop the service.
- For an update, save the current image digest and environment file, change the digest, run `ride_compose pull`, then `ride_compose up -d --wait`. Verify health, identity and a test room. To roll back, restore the previous configuration and repeat with the previous compatible image. Use the same game revision for all riders.
- A room marked public appears only to admitted riders on this instance. Running the stack does not publish your server to a global directory.
