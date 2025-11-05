#!/usr/bin/env bash
BACKENDS=(5001 5002 5003)
for p in "${BACKENDS[@]}"; do
  if curl -s --max-time 2 "http://127.0.0.1:$p/" >/dev/null; then
    echo "OK: $p"
  else
    echo "DOWN: $p"
  fi
done
