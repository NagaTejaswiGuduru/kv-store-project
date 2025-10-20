#!/usr/bin/env bash
set -euo pipefail

echo "[1] set/get basic"
out=$(printf "SET a 1\nGET a\nEXIT\n" | python3 kvstore.py)
echo "$out"
test "$out" = "1"

echo "[2] overwrite last write wins"
out=$(printf "SET a 2\nGET a\nEXIT\n" | python3 kvstore.py)
echo "$out"
test "$out" = "2"

echo "[3] nonexistent get"
out=$(printf "GET nope\nEXIT\n" | python3 kvstore.py)
echo "$out"
test "$out" = "NULL"

echo "[4] persistence across restarts"
printf "SET course IR\nEXIT\n" | python3 kvstore.py >/dev/null
out=$(printf "GET course\nEXIT\n" | python3 kvstore.py)
echo "$out"
test "$out" = "IR"

echo "All smoke tests passed."
