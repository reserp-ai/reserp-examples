#!/usr/bin/env sh

: "${RESERP_API_KEY:?RESERP_API_KEY is required}"
: "${1:?usage: search.sh GOOGLE_SEARCH_URL [search|structured]}"

case "${2:-search}" in
  search) endpoint='https://api.reserp.ai/v2/serp/search' ;;
  structured) endpoint='https://api.reserp.ai/v2/serp/structured' ;;
  *) printf '%s\n' 'response shape must be search or structured' >&2; exit 2 ;;
esac

curl --request POST "$endpoint" \
  --header "Authorization: Bearer ${RESERP_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data "{\"url\":\"$1\"}"
