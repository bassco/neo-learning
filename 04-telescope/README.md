# Module 04 — Telescope

## Overview

Telescope is the Swiss Army knife of fuzzy finders in neovim. Built on top of
`plenary.nvim`, it provides a unified interface for searching files, grep
results, buffers, LSP symbols, git objects, and virtually anything else you can
think of. In a LazyVim config, telescope is pre-configured with sensible
defaults and a rich set of keybindings under `<leader>f` (find) and `<leader>s`
(search).

If you have used `fzf.vim` or `ctrlp` in classic vim, telescope is the
successor — faster, more extensible, and deeply integrated with neovim's LSP
and treesitter subsystems.

---

## Keybindings

### Find (`<leader>f`)

| Keybinding     | Action                      |
| -------------- | --------------------------- |
| `<leader>ff`   | Find files (root dir)       |
| `<leader>fF`   | Find files (cwd)            |
| `<leader>fg`   | Live grep (root dir)        |
| `<leader>fG`   | Live grep (cwd)             |
| `<leader>fb`   | Browse buffers              |
| `<leader>fh`   | Help tags                   |
| `<leader>fr`   | Recent files                |
| `<leader>fp`   | Find plugin files            |

### Search (`<leader>s`)

| Keybinding     | Action                      |
| -------------- | --------------------------- |
| `<leader>s"`   | Registers                   |
| `<leader>sa`   | Auto commands               |
| `<leader>sc`   | Command history             |
| `<leader>sC`   | Commands                    |
| `<leader>sd`   | Document diagnostics        |
| `<leader>sD`   | Workspace diagnostics       |
| `<leader>sk`   | Keymaps                     |
| `<leader>sm`   | Marks                       |
| `<leader>ss`   | Document symbols (LSP)      |
| `<leader>sS`   | Workspace symbols (LSP)     |

### Inside the Telescope Window

| Keybinding | Action                     |
| ---------- | -------------------------- |
| `<C-n>`    | Next item                  |
| `<C-p>`    | Previous item              |
| `<CR>`     | Confirm / open selection   |
| `<C-x>`    | Open in horizontal split   |
| `<C-v>`    | Open in vertical split     |
| `<C-t>`    | Open in new tab            |
| `<Esc>`    | Close telescope (normal)   |
| `<C-c>`    | Close telescope (insert)   |
| `<C-u>`    | Scroll preview up          |
| `<C-d>`    | Scroll preview down        |

---

## Concepts

**Root dir vs cwd** — LazyVim detects the project root (usually the nearest
directory with `.git`, `Makefile`, `package.json`, etc.). Lowercase keybindings
search from root; uppercase variants search from your current working
directory. If they differ, the distinction matters.

**Live grep vs find files** — Find files (`ff`) matches on file *names*.
Live grep (`fg`) matches on file *contents*. Use find files when you know the
filename; use live grep when you know a string that appears inside the file.

**Ripgrep under the hood** — Telescope's live grep uses `rg` (ripgrep) by
default. It respects `.gitignore` and is extremely fast on large codebases.

---

## Exercises

Use the practice files in `src/`, `config/`, and `docs/` for these exercises.

### Exercise 1 — Find a file by name
Open telescope with `<leader>ff`. Type `app` and select `src/app.js`.

### Exercise 2 — Find a file in a subdirectory
Use `<leader>ff` and type `settings` to locate `config/settings.json`.

### Exercise 3 — Grep for a unique string
Use `<leader>fg` and search for `TELESCOPE_MARKER_ALPHA`. Which file contains
it? Open the result.

### Exercise 4 — Grep for a function name
Use `<leader>fg` and search for `calculateTotal`. Note which file and line it
appears on.

### Exercise 5 — Browse open buffers
Open at least 3 of the practice files (`:e src/app.js`, `:e src/utils.js`,
`:e docs/guide.md`). Then press `<leader>fb` and switch between them.

### Exercise 6 — Open a result in a vertical split
Use `<leader>ff`, find `utils.js`, but instead of pressing `<CR>`, press
`<C-v>` to open it in a vertical split alongside your current buffer.

### Exercise 7 — Open a result in a horizontal split
Repeat the previous exercise but use `<C-x>` to open in a horizontal split.

### Exercise 8 — Search help tags
Press `<leader>fh` and type `telescope.nvim` to find the telescope help page.
Read the first section.

### Exercise 9 — Search recent files
Press `<leader>fr` to see your recently opened files. Select one to reopen it.

### Exercise 10 — Grep for a pattern across files
Use `<leader>fg` and search for `UNIQUE_ID_`. You should find different
unique markers in each file. Note all four results.

### Exercise 11 — Search keymaps
Press `<leader>sk` and type `telescope` to see all telescope-related keymaps
registered in your config. Browse through the list.

### Exercise 12 — Search command history
Run a few ex commands (`:w`, `:ls`, `:set number`). Then press `<leader>sc`
to browse and re-run a previous command.

### Exercise 13 — Combine grep with splits
Use `<leader>fg` to search for `formatDate`. When you find the result, open
it in a new tab with `<C-t>`.

---

## Tips

- You can type multiple words separated by spaces in telescope — it treats
  them as separate fuzzy tokens. For example, typing `app calc` will match
  a file containing both "app" and "calc" in the path or content.
- Press `<C-/>` inside telescope to see a cheat sheet of all available
  keybindings for the current picker.
- Telescope remembers your last search. Press `<leader>ff` and then
  immediately `<C-p>` to start from where you left off.
