#!/bin/zsh
cd "$(dirname "$0")" || exit 1
open http://127.0.0.1:8880
python3 -m http.server 8880 --bind 127.0.0.1
