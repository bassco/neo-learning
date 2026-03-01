# Module 12 - Snippets (LuaSnip)

## Overview

Snippets are code templates with **placeholders** that you tab through to fill
in. Your config uses **LuaSnip** as the snippet engine and **friendly-snippets**
which provides hundreds of pre-built snippets for many languages (in VSCode
snippet format).

Instead of typing out boilerplate, you type a short prefix, expand the snippet,
and tab through the blanks.

---

## How to Use Snippets

1. **Start typing** a snippet prefix (e.g., `def` in a Python file)
2. The **completion menu** appears showing available snippets (marked with a
   snippet icon)
3. **Select** the snippet and press Enter/confirm to expand it
4. Your cursor lands on the **first placeholder** -- type to fill it in
5. Press **`<Tab>`** to jump to the next placeholder
6. Press **`<S-Tab>`** (Shift+Tab) to jump back to the previous placeholder
7. **Mirrors** update automatically -- if a placeholder appears in multiple
   places, they all change as you type
8. Press **`<Tab>`** past the last placeholder to finish and exit the snippet

---

## Common Snippet Prefixes by Language

### Python

| Prefix    | Expands to                              |
|-----------|-----------------------------------------|
| `def`     | Function definition                     |
| `class`   | Class with `__init__`                   |
| `if`      | If statement                            |
| `elif`    | Elif clause                             |
| `for`     | For loop                                |
| `while`   | While loop                              |
| `try`     | Try/except block                        |
| `with`    | With (context manager) statement        |
| `import`  | Import statement                        |
| `from`    | From ... import statement               |
| `lambda`  | Lambda expression                       |
| `list`    | List comprehension                      |
| `dict`    | Dictionary comprehension                |
| `main`    | `if __name__ == "__main__":` block      |

### Lua

| Prefix    | Expands to                              |
|-----------|-----------------------------------------|
| `fn`      | Function definition                     |
| `local`   | Local variable/function                 |
| `if`      | If/then/end block                       |
| `for`     | For loop (numeric or ipairs)            |
| `while`   | While loop                              |
| `req`     | `require("...")` statement              |
| `ret`     | Return statement                        |
| `mod`     | Module pattern (`local M = {}`)         |

### Terraform (HCL)

| Prefix     | Expands to                             |
|------------|----------------------------------------|
| `resource` | Resource block                         |
| `variable` | Variable declaration                   |
| `output`   | Output block                           |
| `data`     | Data source block                      |
| `module`   | Module block                           |
| `locals`   | Locals block                           |
| `provider` | Provider block                         |

### JavaScript

| Prefix    | Expands to                              |
|-----------|-----------------------------------------|
| `func`    | Function declaration                    |
| `afunc`   | Async function declaration              |
| `class`   | Class with constructor                  |
| `import`  | Import statement                        |
| `export`  | Export statement                        |
| `if`      | If statement                            |
| `for`     | For loop                                |
| `switch`  | Switch statement                        |
| `try`     | Try/catch block                         |
| `promise` | New Promise                             |
| `fetch`   | Fetch with error handling               |

---

## Tips

- **See available snippets**: Just start typing and watch the completion menu.
  Snippets are usually marked with a distinct icon or label.
- **Snippet vs completion**: The completion menu shows both regular completions
  and snippets. Snippet entries typically have a "snippet" label.
- **Nested snippets**: You can expand a snippet inside another snippet's
  placeholder. Tab navigation handles both levels.
- **Choice nodes**: Some snippets offer choices at a placeholder. If you see
  options, use `Ctrl-n`/`Ctrl-p` to cycle through them.
- **Exit early**: If you want to stop tabbing through placeholders and just
  start editing normally, press `Escape` and you are back in normal mode.
- **LuaSnip commands**: `:LuaSnip` provides commands for managing snippets.
  `:lua require("luasnip").unlink_current()` exits the current snippet.

---

## Exercises

Practice files are provided for each language. Open them in Neovim and follow
the instructions inside each file.

### Practice Files

- `practice.py` -- Python snippet exercises (10 exercises)
- `practice.lua` -- Lua snippet exercises (7 exercises)
- `practice.tf` -- Terraform snippet exercises (7 exercises)
- `practice.js` -- JavaScript snippet exercises (9 exercises)

### General Workflow for Each Exercise

1. Read the exercise comment describing what to create
2. Position your cursor on the blank line below the comment
3. Enter insert mode (`i` or `o`)
4. Type the snippet prefix
5. Select the snippet from the completion menu
6. Tab through placeholders, filling in meaningful values
7. Exit the snippet and review your code

### Bonus Challenges

- **Speed challenge**: Time yourself creating a complete Python class with 3
  methods using only snippets. Try to beat 60 seconds.
- **Nested snippets**: Inside a `class` snippet body, expand a `def` snippet
  for each method. Tab navigation should handle both levels.
- **Terraform stack**: Build a complete small Terraform configuration using
  only snippets -- provider, variables, resources, and outputs.
- **Full JavaScript module**: Create a complete module with imports, a class,
  async functions, and exports using only snippets.
