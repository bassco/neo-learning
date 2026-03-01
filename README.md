# Neovim Plugin Training

A hands-on training program for learning neovim plugins, tailored to a LazyVim configuration.

Each module has a README with a keybinding reference table and progressive exercises, along with practice files to edit freely.

## Getting Started

1. Create a practice branch and do all your work there:
   ```sh
   git checkout -b practice
   ```
2. Open `MENU.md` in neovim to track your progress
3. Work through modules in order — earlier ones build foundations for later ones
4. Check off modules in `MENU.md` as you complete them (`<leader>um` toggles rendered markdown)
5. Commit your practice work as you go — it's your learning journal

## Git Workflow

The `main` branch holds the clean training material. The `practice` branch is where you work.

```sh
# Reset a single file to its original state
git checkout main -- 09-macros/practice.txt

# Reset an entire module
git checkout main -- 02-surround/

# See what you've changed from the original
git diff main

# Save your progress
git add -A && git commit -m "completed module 01"
```

If the training material is updated on `main`, merge it into your practice branch:
```sh
git checkout practice
git merge main
```

## Modules

| # | Module | Focus |
|---|--------|-------|
| 01 | [Buffers and Splits](01-buffers-and-splits/) | Navigate between open files, splits, tabs, tmux panes |
| 02 | [Surround](02-surround/) | Add, delete, change quotes/brackets/tags (mini.surround) |
| 03 | [Flash and Motions](03-flash-and-motions/) | Labeled jumps, treesitter select, extended text objects (flash.nvim, mini.ai) |
| 04 | [Telescope](04-telescope/) | Fuzzy find files, live grep, browse buffers and symbols |
| 05 | [Neo-tree](05-neo-tree/) | File explorer sidebar — create, rename, move, delete files |
| 06 | [LSP with Terraform](06-lsp-terraform/) | Go-to-definition, hover, diagnostics, snippets with AWS resources |
| 07 | [LSP with Python](07-lsp-python/) | LSP navigation, code actions, formatting, venv-selector |
| 08 | [Git Workflow](08-git-workflow/) | Gitsigns hunks, lazygit, search and replace (grug-far) |
| 09 | [Macros](09-macros/) | Record, replay, edit, recursive macros |
| 10 | [Treesitter Text Objects](10-treesitter-textobjects/) | Select and navigate functions, classes, parameters, tags |
| 11 | [Vim-test and Tmux](11-vim-test-and-tmux/) | Run tests from neovim via tmux panes |
| 12 | [Snippets](12-snippets/) | LuaSnip + friendly-snippets for Python, Lua, Terraform, JS |
| 13 | [Which-key and Extras](13-which-key-and-extras/) | Discover keybindings, todo-comments, vim-be-good, sessions |

## Key Notation

Vim keybinding notation uses angle brackets for modifier keys and special keys. Here's how to read them:

### Leader Key

Your LazyVim config sets `<leader>` to **Space**. Whenever you see `<leader>` in a keybinding, press the spacebar first, then the remaining keys in sequence.

Example: `<leader>bd` means press **Space**, then **b**, then **d**.

### Modifier Keys

| Notation | Meaning | macOS / Linux | Windows |
|----------|---------|---------------|---------|
| `<C-?>` | Control + key | `Ctrl + ?` | `Ctrl + ?` |
| `<S-?>` | Shift + key | `Shift + ?` | `Shift + ?` |
| `<A-?>` or `<M-?>` | Alt/Meta + key | `Option + ?` | `Alt + ?` |
| `<D-?>` | Super/Command + key | `Cmd + ?` | `Win + ?` |

### Common Examples from Module 01

| Notation | You press |
|----------|-----------|
| `<C-h>` | `Ctrl + h` |
| `<C-j>` | `Ctrl + j` |
| `<S-h>` | `Shift + h` (i.e. capital H) |
| `<S-l>` | `Shift + l` (i.e. capital L) |
| `<C-Up>` | `Ctrl + Up Arrow` |
| `<leader>\|` | `Space` then `\|` (Shift + backslash) |
| `<leader><tab><tab>` | `Space` then `Tab` then `Tab` |

### Special Keys

| Notation | Key |
|----------|-----|
| `<CR>` | Enter / Return |
| `<Esc>` | Escape |
| `<Tab>` | Tab |
| `<BS>` | Backspace |
| `<Space>` | Spacebar |
| `<Up>` `<Down>` `<Left>` `<Right>` | Arrow keys |

## Prerequisites

- Neovim with LazyVim
- tmux (for modules 01, 11)
- Language servers installed via Mason (terraform-ls, pyright, lua_ls)
