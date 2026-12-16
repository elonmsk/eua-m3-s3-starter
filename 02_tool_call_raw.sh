#!/usr/bin/env bash
# I.B  Declare a read_note tool. The model only RETURNS a tool-call request; it executes nothing.
# Usage:  bash 02_tool_call_raw.sh   (model: MODEL_ID, default qwen/qwen3.8-27b)
MODEL="${MODEL_ID:-qwen/qwen3.8-27b}"
curl -s http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"What is the deadline of my watch station project? The note is Projects/Watch-Station.md\"}
    ],
    \"tools\": [{
      \"type\": \"function\",
      \"function\": {
        \"name\": \"read_note\",
        \"description\": \"Read a markdown note from the vault and return its text.\",
        \"parameters\": {
          \"type\": \"object\",
          \"properties\": {\"path\": {\"type\": \"string\", \"description\": \"Path inside the vault, e.g. Courses/AI-Agents.md\"}},
          \"required\": [\"path\"]
        }
      }
    }],
    \"temperature\": 0
  }"
echo
