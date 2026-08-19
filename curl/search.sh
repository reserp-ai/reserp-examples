#!/usr/bin/env sh

curl --request POST 'https://api.reserp.ai/v1/serp' \
  --header "Authorization: Bearer ${RESERP_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data "{\"url\":\"$1\"}"

