#!/bin/bash
set -e
export $(grep -v '^#' "$(dirname "$0")/../.env" | xargs)

DB_ID="37b5407dc27280cf8eb8f3cd2b1823b4"
TODAY=$(date -u +"%Y-%m-%dT00:00:00Z")

read PAGE_ID CURRENT < <(curl -s -X POST "https://api.notion.com/v1/databases/$DB_ID/query" \
  -H "Authorization: Bearer $NOTION_API" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  --data "{\"filter\":{\"timestamp\":\"created_time\",\"created_time\":{\"on_or_after\":\"$TODAY\"}}}" \
  | python3 -c "
import sys,json
r=json.load(sys.stdin)['results']
print(r[0]['id'].replace('-','') if r else '', r[0]['properties']['Number of applications made']['number'] or 0 if r else 0)
")

NEW=$((CURRENT + 1))

if [ -z "$PAGE_ID" ]; then
  curl -s -X POST "https://api.notion.com/v1/pages" \
    -H "Authorization: Bearer $NOTION_API" \
    -H "Notion-Version: 2022-06-28" \
    -H "Content-Type: application/json" \
    --data "{\"parent\":{\"database_id\":\"$DB_ID\"},\"properties\":{\"Number of applications made\":{\"number\":1}}}" > /dev/null
  echo "New day — applications today: 1"
else
  curl -s -X PATCH "https://api.notion.com/v1/pages/$PAGE_ID" \
    -H "Authorization: Bearer $NOTION_API" \
    -H "Notion-Version: 2022-06-28" \
    -H "Content-Type: application/json" \
    --data "{\"properties\":{\"Number of applications made\":{\"number\":$NEW}}}" > /dev/null
  echo "Applications today: $NEW"
fi
