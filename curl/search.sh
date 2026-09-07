#!/usr/bin/env sh

: "${RESERP_API_KEY:?RESERP_API_KEY is required}"
: "${1:?usage: search.sh GOOGLE_SEARCH_URL [urls|structured]}"

case "${2:-urls}" in
  urls) endpoint='https://api.reserp.ai/v2/serp/urls' ;;
  structured) endpoint='https://api.reserp.ai/v2/serp/structured' ;;
  *) printf '%s\n' 'response shape must be urls or structured' >&2; exit 2 ;;
esac

curl --request POST "$endpoint" \
  --header "Authorization: Bearer ${RESERP_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data "{\"url\":\"$1\"}"
