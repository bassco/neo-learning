# Module 02 - Surround (mini.surround)

## Overview

LazyVim ships with **mini.surround**, a fast and lightweight plugin for adding,
deleting, and replacing surrounding characters (quotes, brackets, tags, etc.).
If you have used tpope's vim-surround before, the concepts are identical but the
keybindings differ. mini.surround uses the `gs` prefix to avoid conflicts with
other default mappings.

The general mental model is:

- **Add** surrounding: `gsa` + motion/text-object + surrounding character
- **Delete** surrounding: `gsd` + surrounding character to remove
- **Replace** surrounding: `gsr` + old character + new character

The power of `gsa` comes from the motion you pair it with. The motion determines
*what text gets surrounded*, and the character determines *what it gets surrounded
with*. Once this clicks, you can surround anything with anything in a few keystrokes.

---

## Keybindings

| Keybinding | Action | Example |
|---|---|---|
| `gsa{motion}{char}` | Add surrounding around motion | `gsaiw"` -- surround inner word with `"` |
| `gsd{char}` | Delete nearest surrounding of type | `gsd"` -- delete surrounding double quotes |
| `gsr{old}{new}` | Replace surrounding | `gsr"'` -- change `"` to `'` |
| `gsf` | Find next surrounding (to the right) | Jump cursor to next surrounding pair |
| `gsF` | Find previous surrounding (to the left) | Jump cursor to previous surrounding pair |
| `gsh` | Highlight surrounding | Visually highlights the nearest surrounding pair |

### Understanding the Motion in `gsa`

The motion after `gsa` determines what text gets surrounded. Common motions:

| Motion | What It Selects | Example with `"` |
|---|---|---|
| `iw` | Inner word | `hello` becomes `"hello"` |
| `iW` | Inner WORD (whitespace-delimited) | `foo-bar` becomes `"foo-bar"` |
| `aw` | A word (includes trailing space) | `hello ` becomes `"hello "` |
| `i)` or `ib` | Inside parentheses | Content inside `(...)` |
| `i]` | Inside brackets | Content inside `[...]` |
| `i}` or `iB` | Inside braces | Content inside `{...}` |
| `it` | Inside HTML tags | Content inside `<div>...</div>` |
| `is` | Inner sentence | Entire sentence |
| `ip` | Inner paragraph | Entire paragraph |
| `2w` | Two words forward | Next two words |
| `$` | To end of line | From cursor to end of line |

### Common Surrounding Characters

| Character | Adds | Notes |
|---|---|---|
| `"` | `"..."` | Double quotes |
| `'` | `'...'` | Single quotes |
| `` ` `` | `` `...` `` | Backticks |
| `(` or `)` | `(...)` | `(` adds with spaces: `( ... )` |
| `[` or `]` | `[...]` | `[` adds with spaces: `[ ... ]` |
| `{` or `}` | `{...}` | `{` adds with spaces: `{ ... }` |
| `<` or `>` | `<...>` | Angle brackets |
| `t` | `<tag>...</tag>` | Prompts for tag name |

---

## Exercises

Open `practice.txt` in neovim and work through these exercises.

### Exercise 1 - Add Double Quotes Around a Word
On the line `hello world`, place your cursor on `hello`. Type `gsaiw"` to surround
it with double quotes. Result: `"hello" world`. Now do the same for `world`.

### Exercise 2 - Add Single Quotes Around a Word
On the line `The variable name is important`, place your cursor on `name`. Type
`gsaiw'` to get `The variable 'name' is important`.

### Exercise 3 - Surround Multiple Words
On the line `say goodbye to old ways`, place your cursor on `goodbye`. Type
`gsa2w"` to surround two words: `say "goodbye to" old ways`. Undo and try
`gsa3w(` to get `say (goodbye to old) ways`.

### Exercise 4 - Replace Surrounding Quotes
On the line `"change these double quotes to single quotes"`, type `gsr"'` to
change the double quotes to single quotes. Result: `'change these double quotes
to single quotes'`.

### Exercise 5 - Delete Surrounding Characters
On the line `(remove these parentheses)`, type `gsd(` or `gsd)` to remove the
parentheses. Result: `remove these parentheses`.

### Exercise 6 - Replace Brackets with Braces
On the line `[swap these brackets for curly braces]`, type `gsr[{` to change
square brackets to curly braces. Result: `{swap these brackets for curly braces}`.

### Exercise 7 - Add HTML Tags
On the line `This needs to be wrapped in a div tag`, select the text you want
with a motion, e.g., place cursor at start and type `gsa$t`, then type `div` when
prompted. Result: `<div>This needs to be wrapped in a div tag</div>`.

### Exercise 8 - Wrap a Word in HTML Strong Tags
On the line `The word IMPORTANT should be wrapped in strong tags`, place cursor
on `IMPORTANT` and type `gsaiwt`, then enter `strong`. Result:
`The word <strong>IMPORTANT</strong> should be wrapped in strong tags`.

### Exercise 9 - Surround a URL with Quotes and Brackets
On the line `url = www.example.com`, place cursor on `www.example.com` and type
`gsaiW"` to quote the URL: `url = "www.example.com"`. Then type `gsr"[` to switch
to brackets: `url = [www.example.com]`.

### Exercise 10 - Add Parentheses to a Function Call
On the line `function_call argument1 argument2`, place cursor on `argument1` and
type `gsa2w(` to get `function_call (argument1 argument2)`. Or use `)` for no
spaces: `function_call (argument1 argument2)`.

### Exercise 11 - Work with Nested Surroundings
On the line `result = calculate value + offset`, first surround `value + offset`
with parentheses by positioning on `value` and typing `gsa2W)`. Then surround the
whole right side with quotes if needed. Practice building up nested layers.

### Exercise 12 - Delete Inner Surrounding
On the line `{'key': "value"}`, place cursor inside the double quotes and type
`gsd"` to remove them: `{'key': value}`. Then type `gsd'` to remove the single
quotes around key: `{key: value}`.

### Exercise 13 - Use `gsh` to Highlight
Navigate to any line with surrounding characters and type `gsh` followed by the
surrounding character (e.g., `gsh"`) to highlight where the surrounding pair is.
This is useful for verifying what will be affected before deleting or replacing.

### Exercise 14 - Surround in Visual Mode
Select text in visual mode (`v` then motion), then type `gsa"` to surround the
selection with double quotes. Practice selecting partial lines and surrounding
them with various characters.
