# Module 13 - Which-key and Extras

## Overview

This module covers discovery tools and miscellaneous plugins that round out
your LazyVim setup. The star of the show is **which-key**, which makes all of
Neovim's keybindings discoverable. No more memorizing -- just press a prefix
key and wait.

---

## Which-key

Press any prefix key and **pause** for a moment. A popup appears showing all
available continuations.

### How to Use

1. Press `<leader>` (Space) and wait about 300ms
2. A popup appears showing all keybinding groups
3. Press the next key to either enter a group or execute a command
4. If you entered a group, another popup shows the next level

### Leader Key Groups

| Prefix           | Group                           |
|------------------|---------------------------------|
| `<leader>b`      | **Buffer** commands             |
| `<leader>c`      | **Code** commands (LSP)         |
| `<leader>f`      | **Find/File** commands          |
| `<leader>g`      | **Git** commands                |
| `<leader>s`      | **Search** commands             |
| `<leader>u`      | **UI toggle** commands          |
| `<leader>w`      | **Window** commands             |
| `<leader><tab>`  | **Tab** commands                |
| `<leader>q`      | **Quit/Session** commands       |
| `<leader>x`      | **Diagnostics/Quickfix**        |

### Non-leader Prefixes

Which-key also works with other prefix keys:

| Prefix  | Shows                                         |
|---------|-----------------------------------------------|
| `g`     | All `g`-prefixed commands (go-to, etc.)       |
| `]`     | All forward bracket commands (next item)       |
| `[`     | All backward bracket commands (prev item)      |
| `z`     | All fold and scroll commands                   |
| `"`     | Register selection (before paste/yank)         |

---

## Todo-comments

Highlights special comment keywords in your code with distinct colors:

| Keyword  | Color   | Purpose                              |
|----------|---------|--------------------------------------|
| `TODO`   | Blue    | Something to implement               |
| `FIXME`  | Red     | Something broken that needs fixing   |
| `HACK`   | Orange  | Workaround, not a proper solution    |
| `NOTE`   | Green   | Important information                |
| `WARN`   | Yellow  | Warning, pay attention               |
| `PERF`   | Purple  | Performance concern                  |

### Keybindings

| Key              | Action                             |
|------------------|------------------------------------|
| `]t`             | Jump to next todo comment          |
| `[t`             | Jump to previous todo comment      |
| `:TodoTelescope` | Search all todos via Telescope     |
| `:TodoQuickFix`  | All todos in the quickfix list     |
| `:TodoLocList`   | All todos in the location list     |

---

## vim-be-good

A game for practicing Vim motions. Great for building muscle memory.

### How to Use

| Command       | Action                              |
|---------------|-------------------------------------|
| `:VimBeGood`  | Launch the game                     |

### Game Modes

- **hjkl** -- Practice basic cursor movement
- **words** -- Practice word motions (w, b, e)
- **lines** -- Practice line-based navigation
- **whack-a-mole** -- React to targets using motions

---

## Persistence (Session Management)

Automatically saves and restores your editing session (open buffers, cursor
positions, window layout).

| Key            | Action                                      |
|----------------|---------------------------------------------|
| `<leader>qs`   | **Restore** session for current directory   |
| `<leader>ql`   | **Restore** last session (any directory)    |
| `<leader>qd`   | **Don't save** current session on exit      |

### How Sessions Work

- When you quit Neovim, the current session is automatically saved
- Next time you open Neovim in the same directory, use `<leader>qs` to
  restore exactly where you left off
- `<leader>ql` restores your most recent session regardless of directory
- `<leader>qd` prevents saving when you want a clean start next time

---

## Noice

Enhanced UI for messages, command line, and notifications.

| Command          | Action                              |
|------------------|-------------------------------------|
| `:Noice`         | View full message history           |
| `:Noice errors`  | View only error messages            |
| `:Noice last`    | View last message                   |
| `:Noice dismiss` | Dismiss all visible notifications   |

---

## Useful UI Toggles

These are all under the `<leader>u` group:

| Key            | Toggle                                |
|----------------|---------------------------------------|
| `<leader>uf`   | Auto-format on save                  |
| `<leader>us`   | Spell check                          |
| `<leader>uw`   | Word wrap                            |
| `<leader>ud`   | Diagnostics                          |
| `<leader>uh`   | Inlay hints (LSP type hints)         |
| `<leader>um`   | Render-markdown                      |
| `<leader>uZ`   | Zen mode                             |
| `<leader>ul`   | Line numbers                         |
| `<leader>uL`   | Relative line numbers                |
| `<leader>uc`   | Conceal level                        |
| `<leader>uT`   | Treesitter highlighting              |

---

## Exercises

### Exercise 1: Explore leader groups
Press `<leader>` and wait. Read through all the available groups. Press
`<Escape>` to dismiss. Now press `<leader>b` to see all buffer commands.
Try `<leader>f` for file commands.

### Exercise 2: Discover g-commands
In normal mode, press `g` and wait. Explore the popup. Try `gd` (go to
definition), `gr` (references), `gD` (declaration). Press Escape to cancel.

### Exercise 3: Discover bracket commands
Press `]` and wait. See all the "next" commands available. Press `[` to see
all the "previous" commands. Note how treesitter text objects (`]f`, `]c`)
appear here alongside diagnostic jumps and more.

### Exercise 4: Navigate todo comments
Open `practice.txt`. Use `]t` to jump forward through all the TODO, FIXME,
HACK, NOTE, WARN, and PERF comments. Use `[t` to go back. Notice how each
keyword type has a different highlight color.

### Exercise 5: Search todos with Telescope
Run `:TodoTelescope` to see all todo comments across the project. You can
filter by keyword type in the Telescope prompt. Try typing `FIXME` to filter.

### Exercise 6: Practice with vim-be-good
Run `:VimBeGood` and try each game mode. Aim to complete at least one round
of each mode. Pay attention to which motions feel slow and practice those.

### Exercise 7: Session management
1. Open several files across different modules
2. Arrange some splits
3. Quit Neovim (`:qa`)
4. Re-open Neovim in the same directory
5. Press `<leader>qs` to restore your session
6. Verify your buffers and layout are restored

### Exercise 8: Toggle UI features
Try each of these toggles and observe the effect:
- `<leader>uf` -- toggle auto-format, then save a file to see the difference
- `<leader>us` -- toggle spell check, look for squiggly underlines on misspelled words
- `<leader>uw` -- toggle word wrap on a file with long lines
- `<leader>ud` -- toggle diagnostics on a file with LSP errors/warnings

### Exercise 9: Noice message history
Run `:Noice` to view your message history. Scroll through it to see past
messages, errors, and notifications. Try `:Noice errors` to filter to just
errors.

### Exercise 10: Use which-key to find a new keybinding
Using only which-key discovery (no documentation), find the keybinding for:
1. Deleting the current buffer
2. Opening a floating terminal
3. Toggling relative line numbers
4. Opening lazy.nvim plugin manager
Write down the keybindings you discover.

### Exercise 11: Register exploration
Press `"` in normal mode and wait. Which-key shows all available registers.
Find the `+` register (system clipboard) and the `0` register (last yank).
Yank some text, then use `"0p` to paste from the yank register.

### Exercise 12: Combine everything
Do a complete workflow using skills from this module:
1. Use `<leader>qs` to restore a session
2. Use `<leader>f` commands to find and open a file
3. Navigate TODO comments with `]t`
4. Toggle word wrap with `<leader>uw` to read long comments
5. Use `:TodoTelescope` to get an overview of all project TODOs
6. Use `<leader>ud` to temporarily hide diagnostics while reading
