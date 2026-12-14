# Server directory

The directory is an optional feature for compatible test builds. Sign in to the [server directory](https://servers.bigairmx.racing/) with a completed Big Air MX account to see recently active, approved hosts. The game still supports guest discovery and public play. Your own Race Control uses local accounts. Hosting games, opening an invitation and using Race control work independently of it.

1. Ask the directory operator to enroll your DNS name and port with a public server name and region. Verify control of that name privately. Keep the enrollment key separate from web and game keys. Never post credentials in an issue.
2. On a compatible image, enable [Race control](race-control.md). Add `RIDE_DIRECTORY_KEY` to your protected environment file and append `-f compose.directory.yaml` to the Compose file list. Apply during an idle period. The key is scoped to the enrolled host and port. Treat Docker admin access as access to this key.
3. In Race control, sign in as admin, expand **Server directory** and check **Consider this server for the public directory**. This step enables check-ins. The host shares its DNS name, game port, certificate fingerprint, access mode, description and protocol version every minute. No game invites, room codes or personal rider details are submitted.
4. The directory operator checks the fingerprint and decides whether to list or feature the server. Certificate or protocol changes require another review. The game shows **Join as guest** for public servers. Private servers require an invitation.
5. Uncheck the setting to stop check-ins. The listing disappears from fresh directory requests within 150 seconds of the final check-in. Saved public addresses and valid invites still work while the corresponding access mode allows them. Ask the operator to revoke an exposed key immediately.

## Describe your server

In **Race Control → Server directory**, enter a short description and choose **Save description**. Use up to 160 characters of single-line plain text. Tell riders about your usual activities or schedule. Leave out contact details, credentials and invite codes. Saving leaves your listing consent and guest access unchanged.

On compatible images, `RIDE_DIRECTORY_DESCRIPTION` supplies the initial text. Once you save an edit, including an empty description, the saved value in the identity volume takes precedence. The official directory checks the name, region and description with the Tracks text filters. Allow a minute for changes. If an edit is held or the check is unavailable, the last approved description stays visible. Check the status below the editor.

Cards show the server name, location, description and access level. The game feed remains public and includes connection details, name and region. Descriptions appear only on the signed-in site.
