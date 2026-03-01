# Module 01 - Buffers and Splits

## Overview

If you are coming from traditional vim or other editors, you may be used to thinking
of tabs as "one file per tab." In neovim (and vim), **buffers** are the correct
mental model for working with multiple files. A buffer is simply an in-memory
representation of a file. You can have dozens of buffers open and switch between
them instantly, without cluttering your screen with tabs.

**Key mental shift:** Tabs in vim/neovim are not like browser tabs. A vim tab is
a *layout of windows* (splits), not a single file. The "one buffer per tab" workflow
is an anti-pattern that fights against vim's design. Instead, embrace buffers:

- Open files into buffers freely. They cost almost nothing.
- Use bufferline (provided by LazyVim) for a visual tab bar of your buffers.
- Use splits (windows) to view multiple buffers side by side.
- Reserve actual tabs for truly separate workspaces (e.g., source code vs. tests).

LazyVim ships with **bufferline.nvim** for the visual buffer tab bar and sensible
default keybindings for buffer and window management.

---

## Keybindings

### Buffer Management

| Keybinding | Action |
|---|---|
| `:e <file>` | Open a file in a new buffer |
| `:ls` or `:buffers` | List all open buffers |
| `<S-h>` | Previous buffer (bufferline) |
| `<S-l>` | Next buffer (bufferline) |
| `[b` / `]b` | Previous / next buffer |
| `[B` / `]B` | Move buffer prev / next in bufferline order |
| `<leader>bb` | Switch to alternate (other) buffer |
| `<leader>bd` | Delete current buffer |
| `<leader>bo` | Delete all other buffers |
| `<leader>bD` | Delete buffer and close its window |
| `<leader>bp` | Pin current buffer (bufferline) |
| `<leader>bP` | Delete all non-pinned buffers |
| `<leader>bj` | Pick a buffer by label (bufferline) |
| `<leader>br` | Close all buffers to the right |
| `<leader>bl` | Close all buffers to the left |

### Window (Split) Management

| Keybinding | Action |
|---|---|
| `<leader>-` | Split window horizontally (new split below) |
| `<leader>\|` | Split window vertically (new split to the right) |
| `<C-h>` | Move to the left split |
| `<C-j>` | Move to the split below |
| `<C-k>` | Move to the split above |
| `<C-l>` | Move to the right split |
| `<leader>wd` | Delete (close) current window |
| `<C-Up>` | Increase window height |
| `<C-Down>` | Decrease window height |
| `<C-Left>` | Decrease window width |
| `<C-Right>` | Increase window width |

**Note:** The `<C-h/j/k/l>` navigation bindings also work seamlessly across tmux
panes if you have **vim-tmux-navigator** installed. This means you can treat neovim
splits and tmux panes as one unified navigation space.

### Tab Management

| Keybinding | Action |
|---|---|
| `<leader><tab><tab>` | Create a new tab |
| `<leader><tab>l` | Switch to last visited tab |
| `<leader><tab>f` | Switch to first tab |
| `<leader><tab>o` | Close all other tabs |
| `<leader><tab>]` | Next tab |
| `<leader><tab>[` | Previous tab |
| `<leader><tab>d` | Close current tab |

---

## Exercises

Work through these in order. Open this module's directory in neovim first:

```
cd 01-buffers-and-splits && nvim file1.txt
```

### Exercise 1 - Open Multiple Buffers
Open `file1.txt`, then use `:e file2.txt` to open a second buffer. Use `:e file3.txt`
to open a third. Run `:ls` to confirm all three buffers are loaded.

### Exercise 2 - Cycle Through Buffers
With all three files open, use `<S-l>` to move forward through buffers and `<S-h>`
to move backward. Visit each file and note the bufferline at the top of the screen
updating.

### Exercise 3 - Alternate Buffer
While viewing `file3.txt`, press `<leader>bb` to jump to the alternate buffer (the
last buffer you were in). Press `<leader>bb` again to toggle back. This is extremely
useful for bouncing between two files.

### Exercise 4 - Jump to a Specific Buffer
Open all four files (`file1.txt` through `file4.txt`). Use `<leader>bj` to activate
bufferline's pick mode. Each buffer gets a label letter. Press the letter for
`file2.txt` to jump directly to it.

### Exercise 5 - Delete and Manage Buffers
Open all four files. Navigate to `file3.txt` and press `<leader>bd` to delete it.
Confirm it disappears from the bufferline. Then use `<leader>bo` to close all buffers
except the current one. Run `:ls` to verify.

### Exercise 6 - Pin Buffers
Open all four files. Navigate to `file1.txt` and press `<leader>bp` to pin it.
Do the same for `file2.txt`. Now press `<leader>bP` to delete all non-pinned buffers.
Only `file1.txt` and `file2.txt` should remain.

### Exercise 7 - Horizontal and Vertical Splits
Open `file1.txt`. Press `<leader>|` to create a vertical split, then use `:e file2.txt`
in the new split. Now press `<leader>-` to create a horizontal split below, and
open `file3.txt` there. You should have three panes visible.

### Exercise 8 - Navigate Between Splits
With multiple splits open from Exercise 7, practice navigating between them using
`<C-h>`, `<C-j>`, `<C-k>`, and `<C-l>`. Move to each split and confirm which file
is displayed. Build muscle memory for these motions.

### Exercise 9 - Resize Splits
With two or more splits open, use `<C-Right>` and `<C-Left>` to adjust the width
of vertical splits. Use `<C-Up>` and `<C-Down>` to adjust the height of horizontal
splits. Try to make one split take up roughly 2/3 of the screen.

### Exercise 10 - Close Splits
With multiple splits open, navigate to a split you want to close and press
`<leader>wd`. The window closes but the buffer stays loaded (verify with `:ls`).
This is different from `<leader>bd`, which kills the buffer itself.

### Exercise 11 - Tab Workspaces
Press `<leader><tab><tab>` to create a new tab. Open `file3.txt` and `file4.txt`
in this tab using splits. Switch back to the first tab with `<leader><tab>[`. Notice
that each tab has its own window layout. Use `<leader><tab>l` to toggle between
the last two tabs.

### Exercise 12 - Close Buffers Directionally
Open files in this order: `file1.txt`, `file2.txt`, `file3.txt`, `file4.txt`.
Navigate to `file2.txt` and press `<leader>br` to close all buffers to the right
(file3, file4). Re-open them, navigate to `file3.txt`, and press `<leader>bl`
to close buffers to the left.

### Exercise 13 - Reorder Buffers
Open all four files. Use `[B` and `]B` to move the current buffer left and right
in the bufferline. Rearrange them so they appear in reverse order (file4, file3,
file2, file1).

### Exercise 14 - Combined Workflow
Simulate a real editing session: open `file1.txt`, split vertically, open `file2.txt`
in the right pane. In the left pane, find the word "ENIAC" and yank the line. Navigate
to the right pane with `<C-l>`, paste the line. Switch to `file3.txt` using `<S-l>`,
search for "ACID", yank it, and use `<leader>bb` to jump back and paste. Close all
splits except one with `<leader>wd` and clean up buffers with `<leader>bo`.
