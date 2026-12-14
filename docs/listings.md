# Server directory

The directory is an optional feature for compatible test builds. The [server directory](https://bigairmx-servers.web.app/) shows recently active, approved hosts. The official [Race control](https://bigairmx-control.web.app/) only manages rooms on the official host. Hosting games, opening an invitation and using Race control work independently of it.

1. Ask the directory operator to enroll your DNS name and port with a public server name and region. Verify control of that name privately. Keep the enrollment key separate from web and game keys. Never post credentials in an issue.
2. On a compatible image, enable [Race control](race-control.md). Add `RIDE_DIRECTORY_KEY` to your protected environment file and append `-f compose.directory.yaml` to the Compose file list. Apply during an idle period. The key is scoped to the enrolled host and port. Treat Docker admin access as access to this key.
3. In Race control, sign in as admin, expand **Server directory** and check **Consider this server for the public directory**. This step enables check-ins. The host shares its DNS name, game port, certificate fingerprint and protocol version every minute. No game invites, room codes or personal rider details are submitted.
4. The directory operator checks the fingerprint and decides whether to list or feature the server. Certificate or protocol changes require another review. A listing still requires a matching player invite to join.
5. Uncheck the setting to stop check-ins. The listing disappears from fresh directory requests within 150 seconds of the final check-in. Players who already have an invite can still connect. Ask the operator to revoke an exposed key immediately.
