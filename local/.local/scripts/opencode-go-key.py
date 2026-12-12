#!/usr/bin/env python3
"""Print the active OpenCode (Go/Zen) access token for Pi's `opencode-go` provider.

Installed via stow (`local` package) as ~/.local/scripts/opencode-go-key.py.

Setup on a new machine:
  1. Install OpenCode and log in:  opencode auth login   (pick OpenCode Go/Zen)
  2. Stow these dotfiles:          stow local -t ~/
  3. Register with Pi in ~/.pi/agent/auth.json (never commit that file):
       "opencode-go": { "type": "api_key",
                        "key": "!/absolute/path/to/.local/scripts/opencode-go-key.py" }
  4. Verify:  pi auth check --provider opencode-go

Pi runs this whenever it needs the key, so it always follows OpenCode token
refreshes instead of going stale like a copied static key.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys


def find_opencode() -> str | None:
    found = shutil.which("opencode")
    if found:
        return found
    for rel in (".opencode/bin/opencode", ".local/bin/opencode"):
        cand = os.path.join(os.path.expanduser("~"), rel)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def token_from(value: dict) -> str:
    # Current format: {type: oauth, access: ..., refresh: ...}
    # Legacy format:  {type: api, key: ...}
    return value.get("access") or value.get("key") or ""


def main() -> int:
    binary = find_opencode()
    if binary:
        try:
            raw = subprocess.check_output(
                [binary, "auth", "export"], text=True,
                stderr=subprocess.DEVNULL, timeout=30,
            )
            data = json.loads(raw)
        except Exception:
            data = None
        token = ""
        if isinstance(data, list):  # current `auth export` format
            matches = [c for c in data if c.get("integrationID") == "opencode"]
            cred = next((c for c in matches if c.get("active")),
                        matches[0] if matches else None)
            if cred:
                token = token_from(cred.get("value", {}))
        elif isinstance(data, dict):  # legacy auth.json-style format
            entry = data.get("opencode") or data.get("opencode-go") or {}
            token = token_from(entry)
        if token:
            sys.stdout.write(token)
            return 0
    # Fall back to an explicitly exported API key, if any.
    env_key = os.environ.get("OPENCODE_API_KEY", "").strip()
    if env_key:
        sys.stdout.write(env_key)
        return 0
    print("opencode-go-key: no OpenCode credential found; "
          "run `opencode auth login` first", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
