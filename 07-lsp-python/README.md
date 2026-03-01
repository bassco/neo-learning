# Module 07 - LSP with Python

Practice LSP (Language Server Protocol) features in a Python context.
Your LazyVim config includes **pyright** (type checking), **ruff** (linting),
**black** (formatting), **isort** (import sorting), and **venv-selector** (virtual environment switching).

All of the navigation keybindings from Module 06 apply here as well -- the
difference is that you are now working with Python-specific diagnostics,
code actions, and formatting tools.

---

## LSP Keybindings

| Key | Action |
|-----|--------|
| `gd` | Go to definition -- jump to where a symbol is defined |
| `gr` | Find references -- list every place a symbol is used |
| `gI` | Go to implementation |
| `gy` | Go to type definition |
| `K` | Hover -- view function signatures, docstrings, type info |
| `<leader>ca` | Code action -- auto-import, organize imports, quick fixes |
| `<leader>cr` | Rename symbol across all files |
| `<leader>cf` | Format buffer (uses black + isort) |
| `]d` / `[d` | Jump to next / previous diagnostic |
| `<leader>cv` | Select Python virtual environment (venv-selector) |
| `<leader>ss` | Document symbols -- list all functions/classes in the current file |
| `<leader>sS` | Workspace symbols -- search for symbols across the entire project |

---

## Files in This Module

| File | Purpose |
|------|---------|
| `models.py` | Data models -- navigate definitions and type hierarchy |
| `app.py` | Application logic -- cross-file references and imports |
| `utils.py` | Utility functions -- standalone helpers to explore |
| `exercises.py` | Intentional errors and tasks for hands-on LSP practice |

---

## Exercises

### Navigation

1. **Go to definition**: Open `app.py`. Place your cursor on `UserRole` (line 1
   import) and press `gd`. You should jump to the `UserRole` class in
   `models.py`. Press `<C-o>` to jump back.

2. **Find references**: In `models.py`, place your cursor on the `User` class
   name and press `gr`. Review the list of every file and line that references
   `User`. Select one to jump to it.

3. **Go to implementation**: In `app.py`, place your cursor on `has_permission`
   and press `gI` to jump to its implementation in `models.py`.

4. **Go to type definition**: In `app.py`, place your cursor on the `article`
   variable returned by `create_article`. Press `gy` to jump to the `Article`
   dataclass definition.

5. **Hover**: In `app.py`, place your cursor on `full_display_name()` in the
   `main()` function and press `K`. Read the signature and return type shown in
   the floating window. Press `K` again to enter the hover window for scrolling.

### Diagnostics and Code Actions

6. **Navigate diagnostics**: Open `exercises.py`. Press `]d` repeatedly to jump
   through all the type errors and warnings. Press `[d` to go backwards.

7. **Code actions**: In `exercises.py`, on the line with `id="not_a_number"`,
   press `<leader>ca` to see what quick fixes pyright offers.

8. **Organize imports**: In `exercises.py`, go to the `exercise_unused_imports`
   function. Notice the unused `import json`, `import os`, `import sys`. Press
   `<leader>ca` and choose an action to remove unused imports (or organize them).

### Refactoring

9. **Rename symbol**: In `exercises.py`, place your cursor on `calculate_stats`
   and press `<leader>cr`. Rename it to `compute_statistics`. Verify that all
   references within the function are updated.

10. **Format buffer**: Open `exercises.py` and scroll to `badly_formatted`.
    Press `<leader>cf` to run black + isort. Observe how spacing and indentation
    are corrected.

### Symbol Search

11. **Document symbols**: Open `models.py` and press `<leader>ss`. Browse the
    list of all classes, methods, and fields defined in the file. Select one to
    jump to it.

12. **Workspace symbols**: Press `<leader>sS` and type `slugify`. You should
    see the `slugify` function from `utils.py` appear. Select it to jump there.

### Virtual Environment

13. **Select venv**: Press `<leader>cv` to open the venv selector. If you have
    multiple virtual environments available, pick one and notice how pyright
    diagnostics update based on the installed packages.

---

## Tips

- Pyright gives you real-time type checking. If you see red squiggles, press
  `]d` to jump to them and `K` to understand the issue.
- `<leader>ca` is your Swiss Army knife: it handles auto-imports, removing
  unused imports, extracting variables, and more.
- After renaming with `<leader>cr`, do a `gr` on the renamed symbol to confirm
  all references updated correctly.
- Use `<leader>ss` as a quick way to navigate large files instead of scrolling.
