# Race control

The optional browser console has two roles. An admin can change [guest access](../README.md#public-access), inspect rooms and scores, pause new rooms, manage organized activities, remove riders and end sessions. A rider can reserve and manage their own rooms. An unclaimed reservation expires after ten minutes. Join first with the matching game invitation and room code.

Start from the README setup. Keep the same shell variables and Compose project name. Enable this during setup or when there are no riders. This step recreates the service.

```sh
umask 077
python3 -I web-keys.py "$private/invites" "$private/web" > "$private/web.env"
ride_compose() {
  docker compose -p first-ride --env-file "$private/server.env" --env-file "$private/web.env" \
    -f compose.yaml -f compose.udp.yaml -f compose.console.yaml "$@"
}
ride_compose config --quiet
ride_compose up -d --wait
```

Use a Compose version supporting multiple environment files. Omit the UDP override if you started TCP only. The helper requires a new output directory. It writes separate random keys and prints only digest mappings. Keep `admin.ridekey` private and distribute each rider's matching `.ridekey` separately from their game invitation.

Open [Race control](http://127.0.0.1:38080) on the Docker host or use a private port forward to that exact address. Select the key file to sign in. Sign out when done. Sessions expire after four hours and clear on restart. Regenerate keys into a new directory and recreate the service with the replacement mappings to rotate them.

For remote browser access, use a dedicated HTTPS origin with a reverse proxy to the loopback port. Set `RIDE_WEB_ORIGIN` in the web environment file to the exact external HTTPS origin, without a trailing slash. Preserve Host and Origin. Keep the backend off public networks and unrelated containers off its Docker network. Avoid logging request bodies or cookies. To disable the portal, recreate the service without the console override.
