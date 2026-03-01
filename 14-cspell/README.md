# Module 14 - cspell (Spell Checking)

## Overview

cspell provides spell checking in neovim via nvim-lint with role-based word lists.
Unlike the built-in `:set spell`, cspell understands camelCase, programming
identifiers, and lets you maintain shared word lists across machines.

---

## Word Lists

cspell uses a layered dictionary system. A global config defines shared
vocabulary, and machine-specific overlays add role-specific jargon.

| File | Scope | Machines |
| ---- | ----- | -------- |
| `~/.config/cspell/base-words.txt` | shared vocabulary | all |
| `~/.config/cspell/work-words.txt` | work jargon | work (overlay) |
| `~/.config/cspell/home-words.txt` | personal terms | home (overlay) |

### Global Config

The global config at `~/.config/cspell/cspell.yaml` ties the word lists
together and is referenced by nvim-lint when running cspell.

---

## Adding Words in Neovim

| Key | Action |
|-----|--------|
| `<leader>cw` | Add word under cursor to a dictionary |

When you press `<leader>cw` on an unknown word, you choose where to save it:

- **global** — appends to `base-words.txt` (shared across all machines)
- **project** — creates/updates `cspell.json` in the project root

---

## Per-project Dictionaries

Any project can have its own `cspell.json` at the root. cspell merges project
words with the global config automatically.

Example `cspell.json`:

```json
{
  "words": [
    "myapp",
    "prerender",
    "webhook"
  ]
}
```

---

## How nvim-lint Runs cspell

cspell runs as a linter through nvim-lint. Diagnostics appear inline just like
LSP warnings. The lint triggers on `BufWritePost` and `BufReadPost`.

| Command / Key | Action |
|---------------|--------|
| `<leader>cd` | Line diagnostics (see cspell warnings) |
| `]d` | Jump to next diagnostic |
| `[d` | Jump to previous diagnostic |
| `<leader>xd` | Telescope diagnostics for current buffer |

---

## Exercises

### Exercise 1: Check current diagnostics
Open `practice.txt`. Look for underlined words flagged by cspell. Use `]d`
and `[d` to jump between them. Press `<leader>cd` on a flagged word to read
the diagnostic message.

### Exercise 2: Add a word globally
Place your cursor on a word that is correctly spelled but flagged (like a
technical term). Press `<leader>cw` and choose **global**. Verify the word
was appended to `~/.config/cspell/base-words.txt`. The diagnostic should
disappear on the next lint pass.

### Exercise 3: Add a word to the project
Place your cursor on a project-specific term. Press `<leader>cw` and choose
**project**. Check that a `cspell.json` file was created (or updated) in the
project root. Open it to see the word list.

### Exercise 4: Review your word lists
Open `~/.config/cspell/base-words.txt` in neovim. Review the words you have
added. Remove any that were added by mistake. Save the file.

### Exercise 5: Create a project dictionary from scratch
1. Navigate to a project that has no `cspell.json`
2. Open a file with domain-specific terms
3. Use `<leader>cw` → **project** to add several terms
4. Open the generated `cspell.json` and verify it looks correct
5. Run `:e` to reload and confirm diagnostics cleared for those words

### Exercise 6: Combine with Telescope diagnostics
Open a file with several cspell warnings. Run `<leader>xd` to see all
diagnostics in Telescope. Filter by typing `cspell` to see only spelling
issues. Select one to jump to it, then use `<leader>cw` to fix it.
