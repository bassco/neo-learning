# Module 10 - Treesitter Text Objects

## Overview

Treesitter parses your code into an Abstract Syntax Tree (AST) -- a structured
representation of your code's syntax. Text objects built on treesitter let you
select and operate on **semantic** code units: functions, classes, arguments,
loops, conditionals, and more.

This is a major upgrade over Vim's built-in text objects (like `iw`, `i{`, `i"`).
Instead of matching delimiters, treesitter *understands* your code structure.

Two plugins work together here:

- **nvim-treesitter-textobjects** -- provides `af`, `if`, `ac`, `ic`, etc.
- **mini.ai** -- extends and enhances the `a`/`i` text object system

---

## Keybindings - Navigation

Move between code structures without searching or scrolling:

| Key       | Action                      |
|-----------|-----------------------------|
| `]f`      | Next function start         |
| `[f`      | Previous function start     |
| `]F`      | Next function end           |
| `[F`      | Previous function end       |
| `]c`      | Next class start            |
| `[c`      | Previous class start        |
| `]C`      | Next class end              |
| `[C`      | Previous class end          |
| `]a`      | Next parameter/argument     |
| `[a`      | Previous parameter/argument |

These work in normal mode. Your cursor jumps to the target location.

---

## Keybindings - Selection (use with operators)

These text objects work with any Vim operator: `d` (delete), `y` (yank),
`c` (change), `v` (visual select), `>` (indent), etc.

| Key       | Action                                     |
|-----------|--------------------------------------------|
| `af`      | **A**round **f**unction (whole function including def/signature) |
| `if`      | **I**nside **f**unction (function body only) |
| `ac`      | **A**round **c**lass (whole class)          |
| `ic`      | **I**nside **c**lass (class body only)      |
| `ao`      | **A**round bl**o**ck/conditional/loop       |
| `io`      | **I**nside bl**o**ck/conditional/loop       |
| `at`      | **A**round **t**ag (HTML/JSX)               |
| `it`      | **I**nside **t**ag (HTML/JSX)               |
| `aa`      | **A**round **a**rgument/parameter           |
| `ia`      | **I**nside **a**rgument/parameter           |

---

## Common Examples

| Keystrokes | What it does                                          |
|------------|-------------------------------------------------------|
| `daf`      | Delete an entire function (including the def line)    |
| `yif`      | Yank the body of a function (not the signature)       |
| `vac`      | Visually select an entire class                       |
| `vic`      | Visually select the inside of a class                 |
| `cia`      | Change inside an argument (replace a parameter)       |
| `daa`      | Delete an argument including the trailing comma        |
| `yao`      | Yank an entire loop or conditional block              |
| `cio`      | Change the inside of a loop or conditional            |
| `dat`      | Delete an HTML tag and its contents                   |
| `cit`      | Change the text inside an HTML tag                    |
| `vaf`      | Visually select a function, then extend with `af`     |

---

## Exercises

Open `example.py` and practice the following:

### Exercise 1: Navigate functions
Place your cursor at the top of the file. Use `]f` repeatedly to jump through
every function start. Then use `[f` to go back. Count how many functions there
are.

### Exercise 2: Navigate classes
Use `]c` and `[c` to jump between the three classes: `Priority`, `Task`, and
`TaskQueue`.

### Exercise 3: Delete a function
Navigate to the `is_overdue` method in the `Task` class. Use `daf` to delete
the entire function. Undo with `u`.

### Exercise 4: Yank a function
Navigate to the `complete` method. Use `yif` to yank just the function body.
Move to the end of the file and paste with `p`. Undo everything with `u`.

### Exercise 5: Change a parameter
Navigate to the `add_subtask` method signature. Place your cursor on the `name`
parameter. Use `cia` to change the argument name. Press Escape and undo.

### Exercise 6: Select a class
Navigate to the `TaskQueue` class. Use `vac` to visually select the entire class.
Notice it includes the class keyword, name, and all methods. Press Escape.

### Exercise 7: Work with loops
Find the `complete` method in the `Task` class. Place your cursor on the `for`
loop. Use `vio` to select the inside of the loop. Then try `vao` for the whole
loop. Press Escape.

### Exercise 8: Work with conditionals
Navigate to the `is_overdue` method. Use `vao` on the first `if` statement.
Notice it selects the if block. Press Escape.

### Exercise 9: Chain operations
Navigate to `process_queue`. Use `daf` to delete it. Then use `u` to undo.
Now try `yaf` to yank it, go to the end of file, and paste with `p`.
Undo everything.

### Exercise 10: Practice in Lua
Open `example.lua`. Use `]f` and `[f` to navigate functions. Try `daf` on
the `validate_config` function. Try `vif` on `M.setup` to see just the body.
Undo everything.

### Exercise 11: HTML tag objects
Open `example.html`. Navigate to the `<nav>` element. Use `vit` to select
the inside of the tag. Then use `vat` to select the whole tag. Try `dit` on
a `<li>` element, then `cit` on a `<span>`. Undo everything.

### Exercise 12: Combine with navigation
In `example.py`, try this workflow: `]f` to jump to a function, `vaf` to
select it, `y` to yank, `]c` to jump to next class, `o` to open a line,
`p` to paste. This simulates moving a method between classes. Undo.

### Exercise 13: Delete all arguments
In `example.py`, find a function with multiple parameters. Use `dia` to delete
the first argument, then `.` (dot repeat) to keep deleting arguments. Undo.

---

## Tips

- These text objects are **repeatable with `.`** -- delete one function with
  `daf`, then press `.` on the next function to delete it too.
- In visual mode, pressing the same text object **extends** the selection.
  `vaf` selects one function; pressing `af` again extends to include the next.
- Text objects work with **counts**: `d2af` deletes two functions.
- If a text object does not seem to work, the treesitter parser for that
  language might not be installed. Run `:TSInstall <language>` to fix it.
