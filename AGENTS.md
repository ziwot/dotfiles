# AGENTS.md

Personal dotfiles managed with [GNU Stow](https://www.gnu.org/software/stow/).
Each top-level directory is one stow package symlinked into `$HOME`. There is
no build, test, or lint step — stowing is the only operation.

## Layout

Repo paths mirror their target path under `$HOME`:

| Package  | Stows to        | Contents |
| -------- | --------------- | -------- |
| `config/`| `~/.config`     | `tmux/`, `zsh/`, `nvim/`, `lf/`, `ghostty/`, `litecli/`, `pgcli/` |
| `home/`  | `~`             | dotfiles living directly in `$HOME`: `.zshrc`, `.gitconfig`, `.myclirc`, `.flatpak_aliases` |
| `local/` | `~/.local`      | `scripts/` (`opencode-go-key.py`, `tmux-sessionizer`, `install-font`) |
| `pi/`    | `~/.pi/agent`   | Pi: `settings.json`, `themes/`, `prompts/` |

So `config/.config/nvim/init.lua` becomes `~/.config/nvim/init.lua`, and
`pi/.pi/agent/settings.json` becomes `~/.pi/agent/settings.json`. A new package
must repeat the target path inside its own directory tree, never collapse it.

## Commands

```sh
stow -nv */ -t ~/   # dry run everything (always do this first)
stow */ -t ~/       # link everything
stow nvim -t ~/     # wrong: packages are the top-level dirs (config, home, local, pi)
stow config -t ~/   # link one package
stow -D config -t ~/ # unlink one package
```

Before stowing over an existing real file, back it up and remove it: stow
refuses to replace non-symlinks in the target.

## Conventions

- Commit messages: lowercase, area-prefixed when one config is affected, e.g.
  `tmux: enable extended keys with csi-u format`, `nvim: add pi-nvim plugin`,
  `pi: add /init prompt template`. Cross-cutting work uses a plain verb
  (`add opencode-go-key script for pi`, `chore: ...`).
- `.editorconfig`: 4 spaces, LF, UTF-8, final newline, 80 columns. Markdown
  keeps trailing whitespace.
- Neovim Lua: 2 spaces per `stylua.toml`, `no_call_parentheses = true`. Plugin
  specs live in `lua/custom/plugins/`, options/keymaps/colorscheme in
  `plugin/`. `config/.config/nvim/.gitignore` excludes `lazy-lock.json`, so the
  lockfile stays per machine — do not force-add it.
- Zsh is split into modules (`zsh-exports`, `zsh-aliases`, `zsh-functions`,
  `zsh-prompt`, `zsh-vim-mode`) sourced from `config/.config/zsh/.zshrc`;
  `home/.zshrc` only sets `ZDOTDIR` and sources it.
- README documents install steps and per-tool one-time setup. Update it whenever
  a package or a manual step is added.

## Never commit

- Gitignored plugin/vendor trees: `config/.config/zsh/plugins/`,
  `config/.config/tmux/plugins/`, `*.log`, `zsh-secrets`, `.zcompdump`, and
  `config/.config/nvim/lazy-lock.json`.
- Credentials: `~/.pi/agent/auth.json`, `~/.pi/agent/token`, and the
  `~/.pi/agent/pi-freeflow*` state files (the relay state holds a token).
- `~/.pi/agent/settings.json` is a symlink into the repo and Pi appends
  `lastChangelogVersion`, `extensionChangelogVersions`, and `radiusIntroShown`
  at runtime. Strip those keys before committing; keep only intentional
  settings.

## Change checklist

1. `stow -nv */ -t ~/` to confirm the tree maps where you expect.
2. `stow <package> -t ~/` and test the tool (open `nvim`, reload `zsh`, start
   `tmux`, run `pi`).
3. Update README if install or one-time steps changed.
4. One concern per commit.
