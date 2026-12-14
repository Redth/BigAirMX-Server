# Race Control

The web console is optional. A community server uses local usernames and passwords. Each server has its own accounts. Choose a unique password for each one. Official Big Air MX credentials belong only on official sites. Public multiplayer still works without signing in.

## Set up local users

Use an account-enabled image and the same Compose project and private folder as the [server setup](../README.md). Keep the old settings until you have tested the replacement. Applying changes restarts the game server, so wait until everyone has left.

```sh
umask 077
python3 -I web-users.py --admin manager --rider alex --rider sam > "$private/users.env"
ride_compose() {
  docker compose -p first-ride --env-file "$private/server.env" --env-file "$private/users.env" \
    -f compose.yaml -f compose.udp.yaml -f compose.console.yaml "$@"
}
ride_compose config --quiet
ride_compose up -d --wait
```

Omit the UDP overlay for a TCP-only installation. The helper prompts for each password twice. Use at least 12 characters. Names use lowercase letters, digits, underscores or dashes. Provide one or more admins and optionally add riders. The private environment file contains salted password hashes. Give users their own login details through a private channel. Never share the environment file.

Visit [Race Control](http://127.0.0.1:38080) on the Docker host or use a private tunnel to that address. For remote use, set `RIDE_WEB_ORIGIN` to a dedicated HTTPS origin without a trailing slash. Preserve Host and Origin through a reverse proxy to the loopback port. Avoid logging request bodies or cookies.

**Admins** manage access, directory consent and all rooms. **Riders** can reserve a room and manage it while they are the organizer. To change passwords or remove an account, generate a new list with the accounts to keep in a new private environment file and apply it when idle. Replace the entire list in that operation. Keep at least one admin. Sessions expire after four hours and clear on restart.

## Manage your own room

* **Start in the browser.** Reserve a room. Enter the private 12-character host code under **Multiplayer → Join by code** within ten minutes. This code works once. Share the six-character room code with friends after you join.
* **Start in the game.** Open **Room controls → Pair with Race Control** as the organizer. Enter the private code in **My rooms** within two minutes. Quick Race has no organizer controls.
* **Change organizers.** Leaving removes the previous organizer's web access. The new organizer can request their own pairing code.

A private game server still needs game invitations. Those are separate from console sign-in. Switching a server to public access lets anyone ride without giving them console access.

## Migrate from web keys

Replace the previous console overlay and web key mappings with the new overlay and `RIDE_WEB_ACCOUNTS`. Keep the identity volume, hostname, game invitations, directory settings and project name. Test a local admin and rider login before retiring the old files. To roll back, restore the matching previous image, overlay and private environment file together.
