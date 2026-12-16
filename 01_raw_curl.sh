#!/usr/bin/env bash
# I.A  Raw request to the local LM Studio server (OpenAI-compatible endpoint).
# Usage:  bash 01_raw_curl.sh        (model: MODEL_ID, default qwen/qwen3.8-27b)
MODEL="${MODEL_ID:-qwen/qwen3.8-27b}"
curl -s http://localhost:1234/v1/models
echo
curl -s http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {\"role\": \"system\", \"content\": \"You are a concise assistant.\"},
      {\"role\": \"user\", \"content\": \"In one sentence: what is an Obsidian vault?\"}
    ],
    \"temperature\": 0
  }"
echo
