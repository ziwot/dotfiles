# dotfiles

## Dependencies

- bat
- neovim
- fd
- fzf
- ghostty
- kitty
- lf
- pistol
- ripgrep
- tmux
- uv
- zoxide
- zsh

## Installing

Run `stow` to symlink everything or just select what you want

```sh
stow */ -t ~/ # Everything (the '/' ignores the README)
```

```sh
stow zsh # Just my zsh config
```

```sh
stow -nv */ -t ~/ # simulation
```

### lf

The [lf](https://github.com/gokcehan/lf) config requires [kitty](https://sw.kovidgoyal.net/kitty/) and 
[pistol](https://github.com/doronbehar/pistol)to be installed, 
see [docs](https://github.com/gokcehan/lf/wiki/Previews#with-kitty-and-pistol)

### tmux

Install plugins with `prefix + I`

### uv

using it for python cli tools (mycli, pgcli, litecli...): 

```
uv tool install <tool>
```

### conf

```sh
 npm config set prefix "${HOME}/.npm-packages"
```

### Pi

The `pi` package covers `~/.pi/agent/settings.json` (default model/provider,
theme, `packages` list of extensions), `~/.pi/agent/themes/` and
`~/.pi/agent/prompts/`.

```sh
stow pi -t ~/
```

`prompts/init.md` is the OpenCode `/init` equivalent: `/init [focus]` asks Pi to
write or update the project's `AGENTS.md`.

`packages` also pulls in `@narumitw/pi-plan-mode`, the read-only planning mode:
/plan to enter it, answer the questionnaire, review and approve the plan, then
pick a handoff. Reinstall on a fresh machine with
`pi install npm:@narumitw/pi-plan-mode` (it rewrites this settings.json, so
commit only the added `packages` entry). Its own settings live in
`~/.pi/agent/pi-plan-mode.json`, which is not tracked here.

Pi writes `lastChangelogVersion`, `extensionChangelogVersions` and
`radiusIntroShown` into `settings.json` on updates. Writes follow the stow
symlink, so those keys show up as repo changes: drop them before committing.

Never stow or commit `auth.json`, `token`, `models-store.json`, `sessions/`,
`install/`, `npm/`, `bin/` or the `pi-freeflow*` state files (the relay state
contains an auth token).

### Pi + OpenCode Go

`local/.local/scripts/opencode-go-key.py` (stowed to
`~/.local/scripts/opencode-go-key.py`) prints the active OpenCode access
token so Pi can use an OpenCode Go login through its built-in
`opencode-go` provider. It contains no secret; it reads whatever
`opencode auth login` stored on that machine.

One-time registration on each machine (never commit `~/.pi/agent/auth.json`,
it holds credentials):

```sh
opencode auth login   # pick OpenCode Go / Zen
stow local -t ~/      # or: ln -s "$PWD/local/.local/scripts/opencode-go-key.py" ~/.local/scripts/
python3 - <<'PY'
import json, os, pathlib
p = pathlib.Path.home() / ".pi/agent/auth.json"
auth = json.loads(p.read_text()) if p.exists() else {}
script = str(pathlib.Path.home() / ".local/scripts/opencode-go-key.py")
auth["opencode-go"] = {"type": "api_key", "key": f"!{script}"}
p.write_text(json.dumps(auth, indent=2) + "\n")
os.chmod(p, 0o600)
PY
pi auth check --provider opencode-go   # expect {"status":"ready", ...}
```

## Resources

- <https://www.youtube.com/@teej_dv>
- <https://systemcrafters.cc>
- <https://www.lunarvim.org>
- <https://www.youtube.com/c/ThePrimeagen>
- <https://github.com/ChristianChiarulli/Machfiles>
- <https://www.davidbegin.com/how-i-use-tmux/>
- <https://github.com/Antonio-Bennett/lvim>
- <https://github.com/abzcoding/>
- <https://lukesmith.xyz/>
- <https://github.com/rwxrob>
- <https://git.sr.ht/~whynothugo/dotfiles/>
- <https://github.com/dreamsofcode-io/tmux>
- <https://afridi.dev/articles/organize-your-zsh-configurations-and-plugins/>
- <https://github.com/edr3x/tmux-sessionizer>
