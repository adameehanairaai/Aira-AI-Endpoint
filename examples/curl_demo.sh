#!/usr/bin/env bash
# Aira Sovereign AI Gateway - Instant Terminal cURL Test

echo "Querying Aira-3-Flash sub-second endpoint..."
curl -s -X POST https://airaai-8ibs.onrender.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "aira-3-flash",
    "messages": [
      {"role": "user", "content": "Introduce yourself and your creator in 1 sentence."}
    ]
  }' | grep -o '"content":"[^"]*"' | sed 's/"content":"//;s/"//'
echo ""
