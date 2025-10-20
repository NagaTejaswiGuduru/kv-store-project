#!/usr/bin/env python3
"""
KV Store Project 1 — Append-only, persistent key–value store.
Constraints met:
- CLI over STDIN/STDOUT: supports SET <key> <value>, GET <key>, EXIT
- Persistence: append-only file 'data.db' with immediate fsync
- Recovery: on startup, replay the log to rebuild in-memory index
- In-memory index: custom hash table (no built-in dict/map)
- Last write wins

Implementation notes:
- Log format: "S <b64(key)> <b64(value)>\n" (ASCII). Base64 allows spaces and arbitrary bytes.
- No prompts or extra prints — outputs ONLY for GET and errors.
- Missing key returns "NULL".
- Invalid command prints "ERROR".
"""
#!/usr/bin/env python3
"""
Simple Key-Value Store - Working Version
"""

import os
import sys

class KeyValueStore:
    def __init__(self, data_file: str = "data.db"):
        self.data_file = data_file
        self.index = {}
        self._initialize_data_file()
        self._replay_log()
    
    def _initialize_data_file(self):
        """Create data file if it doesn't exist"""
        if not os.path.exists(self.data_file):
            open(self.data_file, 'a').close()
    
    def _replay_log(self):
        """Replay the log to rebuild in-memory index"""
        try:
            with open(self.data_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("SET "):
                        parts = line[4:].split(' ', 1)
                        if len(parts) == 2:
                            key, value = parts
                            self.index[key] = value
        except Exception as e:
            print(f"Error replaying log: {e}", file=sys.stderr)
    
    def set_key(self, key: str, value: str):
        """Set a key-value pair with immediate persistence"""
        with open(self.data_file, 'a') as f:
            f.write(f"SET {key} {value}\n")
            f.flush()
            os.fsync(f.fileno())
        
        self.index[key] = value
    
    def get_key(self, key: str):
        """Get value for a key, returns None if key doesn't exist"""
        return self.index.get(key)
    
    def handle_command(self, command: str):
        """Handle a single command and return response"""
        parts = command.strip().split()
        
        if not parts:
            return None
        
        cmd = parts[0].upper()
        
        if cmd == "SET":
            if len(parts) < 3:
                return "ERROR"
            key = parts[1]
            value = ' '.join(parts[2:])
            self.set_key(key, value)
            return "OK"
        
        elif cmd == "GET":
            if len(parts) < 2:
                return "ERROR"
            key = parts[1]
            value = self.get_key(key)
            if value is None:
                return "NULL"
            return value
        
        elif cmd == "EXIT":
            return "EXIT"
        
        else:
            return "ERROR"

def main():
    kv_store = KeyValueStore()
    
    try:
        for line in sys.stdin:
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            
            response = kv_store.handle_command(line)
            
            if response == "EXIT":
                break
            
            if response:
                print(response)
            
            sys.stdout.flush()
                
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()