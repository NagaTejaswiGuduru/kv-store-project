# KV Store — Project 1 (Append-only)

**Language:** Python 3 (no built-in dict/map used for the in-memory index)  
**CLI:** `SET <key> <value>`, `GET <key>`, `EXIT`  
**Persistence:** Append-only `data.db` with fsync on every write.  
**Recovery:** Replays the log at startup to rebuild a custom in-memory hash index.  
**Semantics:** Last write wins.  
**Testing:** Works with piping (black-box). No interactive prompts are printed.

---

## Quick Start

```bash
# 1) Ensure Python 3.9+ is installed
python3 --version

# 2) Run the server (reads from STDIN)
python3 kvstore.py
```

Try a quick session:

```bash
echo -e "SET a 1\nGET a\nEXIT\n" | python3 kvstore.py
# Output:
# 1
```

Check persistence across restarts:

```bash
echo -e "SET course IR\nEXIT\n" | python3 kvstore.py
echo -e "GET course\nEXIT\n" | python3 kvstore.py
# Output:
# IR
```

`data.db` will be created in the working directory and appended to on each `SET`. The program replays this file on startup, so values persist across restarts.

---

## Implementation Details

- **Append-only log format:** Each write is a single ASCII line:  
  `S <b64(key)> <b64(value)>`  
  Base64 safely handles spaces and non-ASCII characters.
- **Immediate durability:** After each write, the program calls `flush()` and `os.fsync()`.
- **In-memory index:** A small custom hash table implemented with an array of buckets (lists of `Entry` objects). No Python dict/map is used to store key→value.
- **Last write wins:** On log replay and `SET`, the index entry for a key is replaced with the latest value.
- **Error handling:** The program prints `ERROR` for malformed commands; `GET` of a missing key prints `NULL`.

---

## Black-Box Testing (Gradebot)

This CLI is designed for black-box testers that **pipe** commands via STDIN and capture STDOUT. Example:

```bash
# Unix
printf "SET x 10\nGET x\nGET y\nEXIT\n" | python3 kvstore.py
# Expected output:
# 10
# NULL
```

On Windows PowerShell:

```powershell
# Windows
"SET x 10`nGET x`nGET y`nEXIT`n" | python kvstore.py
```

**Rubric screenshot:** After you run the official Gradebot for `project-1`, save the rubric output as `gradebot_screenshot.png` and commit it to your repository (include your EUID in the screenshot per instructions).

---

## Repository Structure

```
.
├── kvstore.py                 # Main program
├── README.md                  # This file
├── test.sh                    # Local smoke tests (Unix)
├── test.ps1                   # Local smoke tests (Windows PowerShell)
└── .gitignore                 # Ignore data.db by default
```

> Note: The program will create `data.db` in the working directory. You can delete it to start fresh.

---

## Local Smoke Tests

### Unix/macOS

```bash
bash test.sh
```

### Windows PowerShell

```powershell
.\test.ps1
```

Both scripts cover: set/get, overwrite, nonexistent get, and persistence after restart.

---

## Git & Tagging

```bash
git init
git add .
git commit -m "Project 1: simple append-only KV store (no dicts in index)"
git tag project-1
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main --tags
```

---

## Design Rationale

- **Why not a dict?** The assignment forbids using built-in dictionary/map types for the in-memory index. The included `SimpleHashIndex` stores entries in lists inside an array of buckets, providing average-case O(1) `SET`/`GET` without relying on `dict`.
- **Why base64?** It avoids headaches with spaces and special characters in keys/values while keeping the log line-oriented and easy to parse.
- **Crash safety:** `flush()` + `os.fsync()` after each append minimizes data loss if the process/machine crashes between writes.
- **Portability:** Pure Python standard library. No third-party dependencies.

---

## Notes

- Keys are treated as single tokens at the CLI level (no spaces). Values may contain spaces (everything after the key).
- `EXIT` cleanly terminates the program; EOF on STDIN also ends execution.
- If you ever need to inspect the log manually, remember it's base64-encoded:  
  `echo "S <b64k> <b64v>" | awk '{print $2, $3}' | while read k v; do python3 - <<PY\nimport base64,sys;print(base64.b64decode(sys.argv[1]).decode(), base64.b64decode(sys.argv[2]).decode())\nPY "$k" "$v"; done`

Good luck — and tag the final working version as **`project-1`**!
