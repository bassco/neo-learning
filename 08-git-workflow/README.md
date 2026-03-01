# Module 08 - Git Workflow

Practice git integration inside Neovim using **gitsigns.nvim**, **lazygit**
(via LazyVim's built-in integration), and **grug-far.nvim** for project-wide
search and replace.

---

## Gitsigns Keybindings

Gitsigns operates on "hunks" -- contiguous blocks of changed lines relative to
the git index.

| Key | Action |
|-----|--------|
| `]c` / `[c` | Jump to next / previous hunk |
| `<leader>ghs` | Stage hunk under cursor |
| `<leader>ghr` | Reset hunk (discard changes in this hunk) |
| `<leader>ghS` | Stage entire buffer |
| `<leader>ghR` | Reset entire buffer |
| `<leader>ghp` | Preview hunk in a floating window |
| `<leader>ghb` | Blame current line (show who last changed it) |
| `<leader>ghd` | Diff this file against the index |
| `<leader>ghD` | Diff this file against the last commit (~) |

## Lazygit Keybindings

Lazygit is a full terminal UI for git. LazyVim opens it in a floating terminal.

| Key | Action |
|-----|--------|
| `<leader>gg` | Open lazygit (root dir of project) |
| `<leader>gG` | Open lazygit (current working directory) |
| `<leader>gb` | Git blame line |
| `<leader>gf` | Git file history (log for current file) |

## Grug-far (Search and Replace)

| Key | Action |
|-----|--------|
| `<leader>sr` | Open grug-far for project-wide search and replace |

---

## Files in This Module

| File | Purpose |
|------|---------|
| `server.py` | A small HTTP server -- make edits to practice hunks |
| `config.yaml` | Configuration file -- practice staging individual hunks |

---

## Exercises

### Setup

Before starting, make sure this module directory is inside a git repository
so that gitsigns can detect changes. If it is not, run `git init` in the
project root.

### Hunk Navigation

1. **Create hunks**: Open `server.py`. Make three separate changes in different
   parts of the file (e.g., change the version string, add a new route handler,
   modify `run_server`). Save the file. You should see gitsigns markers in the
   sign column (green for additions, blue for modifications, red for deletions).

2. **Navigate hunks**: Press `]c` to jump to the next hunk. Press `[c` to jump
   to the previous hunk. Move through all your changes.

3. **Preview hunk**: On any hunk, press `<leader>ghp` to see a floating preview
   of what changed. Close it with `q` or `<Esc>`.

### Selective Staging

4. **Stage one hunk**: Make at least two changes in `config.yaml` (e.g., change
   the port number and the log level). Navigate to the first hunk with `]c` and
   press `<leader>ghs` to stage just that hunk. Open lazygit with `<leader>gg`
   to verify only one change is staged.

5. **Reset a hunk**: Navigate to the second (unstaged) hunk in `config.yaml`
   and press `<leader>ghr` to discard that change. The sign column marker should
   disappear.

6. **Stage entire buffer**: Open `server.py` with your earlier changes. Press
   `<leader>ghS` to stage everything in the file at once.

7. **Reset entire buffer**: Make a change to `server.py`, then press
   `<leader>ghR` to discard all unstaged changes in the buffer.

### Blame and History

8. **Blame a line**: Open any file and press `<leader>ghb` on a line. A virtual
   text annotation appears showing the commit hash, author, and date. Press
   `<leader>ghb` again to toggle it off.

9. **Diff this**: Press `<leader>ghd` to open a side-by-side diff of the current
   file against the index. Review the changes, then close the diff window with
   `:q`.

10. **File history**: Press `<leader>gf` to view the git log for the current
    file. Browse commits and see how the file changed over time.

### Lazygit

11. **Open lazygit**: Press `<leader>gg` to open the lazygit TUI. Practice:
    - Staging files (press `space` on a file)
    - Committing (press `c`, type message, then `Enter`)
    - Viewing diffs (press `Enter` on a file in the staged/unstaged panel)
    - Pushing (press `P`)
    - Close lazygit with `q`

### Search and Replace

12. **Project-wide replace**: Press `<leader>sr` to open grug-far. Search for
    `"INFO"` across all files and replace it with `"DEBUG"`. Preview the
    changes before applying. Use the replace button to apply to specific files
    or all matches.

---

## Tips

- Gitsigns markers update in real time as you edit. You do not need to save
  for them to appear.
- Staging individual hunks with `<leader>ghs` lets you craft precise commits
  without leaving Neovim.
- Use `<leader>ghp` (preview) before `<leader>ghr` (reset) to double-check
  that you are discarding the right change.
- In lazygit, press `?` at any time to see all available keybindings for the
  current panel.
- Grug-far supports regex in search patterns. Toggle regex mode with the
  options in the grug-far buffer.
