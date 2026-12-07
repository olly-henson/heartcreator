#!/bin/sh
# Reset one account in the Daily Practice app for a demo recording.
# Usage: tools/dp-reset-demo.sh <email>
# Deletes p:<email>, code:<email>, rl:send:<email> and every tok: whose value is <email>.
# Keeps allow: and mem: (access stays). Prints each key it deletes.
E="$1"; [ -z "$E" ] && { echo "usage: $0 <email>"; exit 1; }
N=492c630661a8484e9713ddc0529812b3
W=$(ls /c/Users/Olly/AppData/Local/npm-cache/_npx/*/node_modules/wrangler/bin/wrangler.js 2>/dev/null | tail -1)
cd "$(dirname "$0")/../delivery/daily-practice-app" || exit 1
node "$W" kv key list --namespace-id $N --remote | node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>JSON.parse(s).forEach(x=>console.log(x.name)))" |
while read k; do
  case "$k" in
    "p:$E"|"code:$E"|"rl:send:$E") ;;
    tok:*) v=$(node "$W" kv key get "$k" --namespace-id $N --remote 2>/dev/null); [ "$v" = "$E" ] || continue ;;
    *) continue ;;
  esac
  echo "DEL $k"; node "$W" kv key delete "$k" --namespace-id $N --remote >/dev/null 2>&1
done
echo "Left for $E:"; node "$W" kv key list --namespace-id $N --remote | grep -F "$E"
