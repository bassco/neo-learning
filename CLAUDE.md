# CLAUDE.md

## Project Overview

This is a neovim plugin training repository with 13 modules. Each module has a README with keybinding tables and exercises, plus practice files.

## Structure

- `MENU.md` — Progress tracker with checkboxes
- `01-*` through `13-*` — Training modules in suggested order
- Each module: `README.md` (lesson) + practice files

## Git Workflow

- `main` branch holds clean training material — do not commit practice work here
- `practice` branch is for doing exercises and tracking progress
- Reset files with `git checkout main -- <path>`

## Commit Convention

All commits must use [Conventional Commits](https://www.conventionalcommits.org/) syntax:

```
<type>(<optional scope>): <description>
```

Types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `style`, `ci`, `perf`

Examples:
- `feat: add module 14 for DAP debugging`
- `docs: update README with new module`
- `chore: add CLAUDE.md and skills`
- `fix: correct keybinding in surround module`

## Conventions

- READMEs use markdown tables for keybinding references
- Exercises are numbered and progressive (simple → complex)
- Practice files contain realistic content appropriate to each plugin
- Terraform files use AWS provider with VPC/EC2/S3/RDS/IAM resources

## Neovim Config

The user's neovim config is at `~/.config/nvim/` (LazyVim-based). Training modules map to installed plugins:

| Module | Plugin(s) |
|--------|-----------|
| 01 Buffers | bufferline.nvim, vim-tmux-navigator |
| 02 Surround | mini.surround |
| 03 Flash/Motions | flash.nvim, mini.ai |
| 04 Telescope | telescope.nvim, telescope-fzf-native |
| 05 Neo-tree | neo-tree.nvim |
| 06 LSP Terraform | nvim-lspconfig, terraformls, telescope-terraform-doc |
| 07 LSP Python | pyright, ruff, venv-selector |
| 08 Git | gitsigns.nvim, lazygit, grug-far.nvim |
| 09 Macros | built-in vim macros |
| 10 Treesitter | nvim-treesitter-textobjects |
| 11 Testing | vim-test, vimux |
| 12 Snippets | LuaSnip, friendly-snippets |
| 13 Extras | which-key, todo-comments, vim-be-good, persistence |
