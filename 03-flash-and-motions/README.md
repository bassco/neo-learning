# Module 03 - Flash and Motions

## Overview

This module covers two powerful LazyVim plugins: **flash.nvim** for labeled jumps
and **mini.ai** for extended text objects. Together, they dramatically expand how
fast and precisely you can navigate and manipulate text.

### flash.nvim

flash.nvim replaces the traditional `/search` workflow with labeled jumps. When
you press `s` and start typing, matching locations are labeled with single
characters. Press the label to jump directly there. No more pressing `n` repeatedly
to cycle through matches.

Flash also integrates with operators. You can use `s` after pressing `d`, `c`, `y`,
or any operator to specify a flash target as the motion. This means you can yank
or delete to any visible location in one or two keystrokes.

### mini.ai

mini.ai extends vim's built-in text objects with smarter versions and new ones for
functions, classes, blocks, and more. Where vim gives you `iw`, `i"`, `i(`, etc.,
mini.ai adds `if` (inside function), `ic` (inside class), `io` (inside block/loop),
and improves the existing ones to work more reliably.

---

## Keybindings

### Flash

| Keybinding | Mode | Action |
|---|---|---|
| `s` | Normal, Visual, Operator-pending | Flash jump: type 1-2 chars, then press the label to jump |
| `S` | Normal, Visual, Operator-pending | Flash treesitter: select a treesitter node by label |
| `r` | Operator-pending | Flash remote: operate on remote text (e.g., `yr{label}` to yank remote word) |
| `R` | Normal, Visual, Operator-pending | Flash treesitter search: treesitter-aware search |
| `<C-s>` | Command mode (during `/` search) | Toggle flash labels in regular search mode |

#### How Flash Jump Works

1. Press `s` in normal mode.
2. Type one or two characters that appear at your target location.
3. Matching locations are highlighted with label characters.
4. Press the label character to jump directly there.

If there is only one match, flash jumps immediately without showing a label.

#### Flash with Operators

Flash becomes extremely powerful when combined with operators:

- `ds{char}{label}` -- delete from cursor to flash target
- `ys{char}{label}` -- yank from cursor to flash target
- `cs{char}{label}` -- change from cursor to flash target

#### Flash Remote (`r`)

Remote mode lets you operate on text at a distant location without moving your
cursor. For example:

- `yr{label}` -- yank the word at the remote label, cursor stays in place
- `dr{label}` -- delete the word at the remote label
- This is great for pulling text from elsewhere on screen without leaving your position

### mini.ai Text Objects

Use these with any operator (`d`, `c`, `y`, `v`, etc.):

| Text Object | What It Selects |
|---|---|
| `af` / `if` | Around / inside function |
| `ac` / `ic` | Around / inside class |
| `ao` / `io` | Around / inside block, conditional, or loop |
| `at` / `it` | Around / inside HTML/XML tag |
| `ad` | Around digit sequence |
| `a"` / `i"` | Around / inside double quotes (improved) |
| `a'` / `i'` | Around / inside single quotes (improved) |
| `a`` / `i`` | Around / inside backticks (improved) |
| `a(` / `i(` | Around / inside parentheses (improved) |
| `a[` / `i[` | Around / inside square brackets (improved) |
| `a{` / `i{` | Around / inside curly braces (improved) |

The "improved" quote and bracket text objects from mini.ai are smarter about
finding the matching pair, especially across lines and in edge cases where vim's
built-in text objects fail.

---

## Exercises

### Flash Exercises

Open `practice.txt` for exercises 1-6 and `code_practice.py` for exercises 7-10.

### Exercise 1 - Basic Flash Jump
Open `practice.txt`. With your cursor at the top of the file, press `s` then type
`qu` to search for "quantum." Labels will appear on each match. Press the label for
the first occurrence of "quantum" to jump there.

### Exercise 2 - Jump to a Specific Occurrence
The word "the" appears many times in `practice.txt`. Press `s`, type `th`, and
notice multiple labels. Jump to the occurrence in the paragraph about cryptography
(near "the encryption"). Flash labels let you skip directly to any match.

### Exercise 3 - Flash with Delete Operator
Place your cursor at the beginning of any long line. Press `ds` then type two
characters that appear near the end of the section you want to delete. Press the
label to delete from your cursor to that point.

### Exercise 4 - Flash with Yank
Place your cursor anywhere. Press `ys`, type characters matching a word elsewhere
on screen, and press the label. The text from your cursor to the target is yanked.
Paste it somewhere with `p`.

### Exercise 5 - Flash Remote Yank
Position your cursor on line 1. Press `yr`, then use flash to target the word
"quantum" somewhere below. The word is yanked to your register without moving your
cursor. Press `p` to paste it at your current location.

### Exercise 6 - Flash in Visual Mode
Enter visual mode with `v`, then press `s` and type characters to flash to a
target. The visual selection extends to the flash target. This is great for
selecting arbitrary ranges of text.

### Exercise 7 - Flash Treesitter Selection
Open `code_practice.py`. Place your cursor inside the `calculate_total` function.
Press `S` to activate treesitter selection. Labels will appear on treesitter nodes
(function, class, expression, etc.). Select the entire function node.

### Exercise 8 - Select a Class with Treesitter
In `code_practice.py`, place your cursor inside `ShoppingCart`. Press `S` and
select the label for the class node. The entire class should be selected. Try
yanking it with `y`.

### Exercise 9 - mini.ai Function Text Object
In `code_practice.py`, place your cursor inside `format_currency`. Type `dif` to
delete the inside of the function (the body). Undo. Type `daf` to delete the
entire function including the `def` line. Undo. Type `yif` to yank just the body.

### Exercise 10 - mini.ai Class Text Object
In `code_practice.py`, place your cursor inside the `Item` class. Type `vic` to
visually select the inside of the class. Then try `vac` to select the entire class
including the `class` line. Practice with `dic`, `yac`, etc.

### Exercise 11 - mini.ai Block/Conditional Text Object
In `code_practice.py`, the `if` block or `for` loop inside functions can be
selected with `vio` (inside block) or `vao` (around block). Navigate to the
generator expression in `calculate_total` and experiment with `io` and `ao`.

### Exercise 12 - Combined Flash and Text Objects
Open `code_practice.py`. From the top of the file, use `s` to flash jump to the
`remove_item` method. Then use `dif` to delete the function body. This is the
core workflow: flash to navigate, text objects to operate.

### Exercise 13 - mini.ai Digit Text Object
Open `practice.txt`. Find a line with numbers (like years or port numbers). Place
your cursor on or near a number and type `dad` to delete the digit sequence, or
`yad` to yank it. The `ad` text object captures the full contiguous digit sequence.

### Exercise 14 - Flash Search Toggle
Press `/` to start a normal search. Type a pattern, then press `<C-s>` to toggle
flash labels on the search results. This combines the power of regex search with
flash's labeled jumping.
