#!/usr/bin/env bash
# Notify the WebSub hub (run by Google) that the RSS feed changed.
# Google subscribes to the hub and fetches the feed right away — the closest
# thing to WordPress' "ping on publish" that Google still honours
# (sitemap ping endpoint was retired in 2023, IndexNow is not used by Google).
set -euo pipefail

HOST="${WEBSUB_HOST:-labudzinski.com}"
FEED="${WEBSUB_FEED:-https://${HOST}/index.xml}"
HUB="${WEBSUB_HUB:-https://pubsubhubbub.appspot.com/}"

echo "websub: verifying feed ${FEED}" >&2
for attempt in 1 2 3 4 5 6; do
  if curl -fsS -o /dev/null "$FEED"; then
    break
  fi
  if [ "$attempt" -eq 6 ]; then
    echo "websub: feed not reachable" >&2
    exit 1
  fi
  sleep 15
done

status="$(curl -sS -o /dev/null -w '%{http_code}' --retry 3 \
  --data-urlencode "hub.mode=publish" \
  --data-urlencode "hub.url=${FEED}" \
  "$HUB")"

# 204 No Content = accepted by the hub.
if [ "$status" != "204" ] && [ "$status" != "200" ]; then
  echo "websub: hub returned HTTP ${status}" >&2
  exit 1
fi
echo "websub: ${status} ${FEED}"
