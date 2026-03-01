# Module 05 — Neo-tree

## Overview

Neo-tree is a file explorer sidebar for neovim, replacing the older NERDTree
and nvim-tree plugins. In a LazyVim config it is the default file explorer,
toggled with `<leader>e`. It shows your project's directory tree, lets you
create, rename, move, copy, and delete files and directories, and provides a
quick way to navigate large project structures without leaving neovim.

If you are coming from vim with NERDTree, the workflow is similar but the
keybindings inside the tree panel are different. Neo-tree also supports
filtering, previewing files, and toggling hidden files.

---

## Keybindings

### Toggle Neo-tree

| Keybinding   | Action                     |
| ------------ | -------------------------- |
| `<leader>e`  | Toggle neo-tree (root dir) |
| `<leader>E`  | Toggle neo-tree (cwd)      |

### Inside Neo-tree

| Keybinding   | Action                                            |
| ------------ | ------------------------------------------------- |
| `<CR>` / `o` | Open file or toggle directory                     |
| `s`          | Open in vertical split                            |
| `S`          | Open in horizontal split                          |
| `a`          | Add file or directory (append `/` for directory)  |
| `d`          | Delete file or directory                          |
| `r`          | Rename                                            |
| `c`          | Copy file to a new location                       |
| `m`          | Move file to a new location                       |
| `y`          | Copy file name to clipboard                       |
| `Y`          | Copy file path to clipboard                       |
| `p`          | Paste (after copy or move)                        |
| `q`          | Close neo-tree                                    |
| `R`          | Refresh the tree                                  |
| `?`          | Show help / keybinding reference                  |
| `H`          | Toggle hidden (dotfiles)                          |
| `/`          | Filter files by name                              |
| `P`          | Toggle file preview                               |

---

## Concepts

**Root dir vs cwd** — Just like telescope, `<leader>e` opens neo-tree at the
project root while `<leader>E` opens it at your current working directory.

**Adding directories** — When you press `a` to add, type the name. If you
want a directory instead of a file, end the name with a `/` character.

**Copy and paste workflow** — Press `c` on a file to mark it for copying.
Navigate to the destination directory and press `p` to paste.

**Filtering** — Press `/` to enter filter mode. Only files matching your
input will be shown. Press `<Esc>` to clear the filter.

---

## Exercises

Use the practice files in `src/`, `config/`, and `docs/` for these exercises.

### Exercise 1 — Open and close neo-tree
Press `<leader>e` to open the file explorer. Browse the tree. Press `q` to
close it.

### Exercise 2 — Navigate the directory tree
Open neo-tree. Expand `src/` by pressing `<CR>` on it, then expand
`src/components/`. Open `Button.jsx` by pressing `<CR>` on the file.

### Exercise 3 — Open a file in a split
Navigate to `src/utils/helpers.js` in neo-tree. Press `s` to open it in a
vertical split alongside your current buffer.

### Exercise 4 — Open in a horizontal split
Navigate to `src/utils/validators.js` in neo-tree. Press `S` to open it in
a horizontal split.

### Exercise 5 — Create a new file
Press `a` inside neo-tree while the cursor is on the `src/components/`
directory. Type `Header.jsx` and press `<CR>`. The file is created and
opened for editing.

### Exercise 6 — Create a new directory
Press `a` inside neo-tree while the cursor is on `src/`. Type `hooks/` (note
the trailing slash) and press `<CR>`. A new directory is created.

### Exercise 7 — Rename a file
Navigate to `config/database.yml` in neo-tree. Press `r`, change the name to
`database.yaml`, and press `<CR>`.

### Exercise 8 — Copy a file's path
Navigate to `src/components/Modal.jsx`. Press `Y` to copy its full path to
the clipboard. Open a scratch buffer (`:enew`) and paste with `p` to verify.

### Exercise 9 — Delete a file
First create a throwaway file: press `a` on `docs/`, type `scratch.txt`,
press `<CR>`. Now navigate to `docs/scratch.txt`, press `d`, and confirm
deletion.

### Exercise 10 — Toggle hidden files
Press `H` to show hidden files (dotfiles). Press `H` again to hide them.

### Exercise 11 — Filter the tree
Press `/` and type `jsx`. Only `.jsx` files should remain visible in the
tree. Press `<Esc>` to clear the filter.

### Exercise 12 — Preview a file
Navigate to `docs/api.md` and press `P` to toggle the preview pane. The
file contents appear without leaving neo-tree. Press `P` again to close.

---

## Tips

- Neo-tree remembers your cursor position and expanded directories between
  toggles. If you close and reopen it, you pick up where you left off.
- You can press `?` at any time inside neo-tree to see the full keybinding
  reference for the current source (filesystem, buffers, git status).
- Neo-tree has three sources: filesystem, buffers, and git_status. You can
  switch between them using the top bar or by mapping keys in your config.
