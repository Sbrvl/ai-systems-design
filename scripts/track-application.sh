#!/bin/bash
set -e

ENV_FILE="$(dirname "$0")/../.env"
if [ -f "$ENV_FILE" ]; then
  export $(grep -v '^#' "$ENV_FILE" | xargs)
fi

DB_ID="37b5407dc27280cf8eb8f3cd2b1823b4"
TODAY=$(date -u +"%Y-%m-%dT00:00:00Z")

RESPONSE=$(curl -s -X POST "https://api.notion.com/v1/databases/$DB_ID/query" \
  -H "Authorization: Bearer $NOTION_API" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  --data "{\"filter\": {\"timestamp\": \"created_time\", \"created_time\": {\"on_or_after\": \"$TODAY\"}}}")

PAGE_ID=$(echo "$RESPONSE" | python3 -c "
import sys, json
results = json.load(sys.stdin)['results']
print(results[0]['id'].replace('-', '') if results else '')
")

CURRENT=$(echo "$RESPONSE" | python3 -c "
import sys, json
results = json.load(sys.stdin)['results']
if results:
    val = results[0]['properties']['Number of applications made']['number']
    print(val if val else 0)
else:
    print(0)
")

NEW=$((CURRENT + 1))

if [ -z "$PAGE_ID" ]; then
  curl -s -X POST "https://api.notion.com/v1/pages" \
    -H "Authorization: Bearer $NOTION_API" \
    -H "Notion-Version: 2022-06-28" \
    -H "Content-Type: application/json" \
    --data "{\"parent\": {\"database_id\": \"$DB_ID\"}, \"properties\": {\"Number of applications made\": {\"number\": 1}}}" > /dev/null
  echo "New day — applications today: 1"
else
  curl -s -X PATCH "https://api.notion.com/v1/pages/$PAGE_ID" \
    -H "Authorization: Bearer $NOTION_API" \
    -H "Notion-Version: 2022-06-28" \
    -H "Content-Type: application/json" \
    --data "{\"properties\": {\"Number of applications made\": {\"number\": $NEW}}}" > /dev/null
  echo "Applications today: $NEW"
fi
