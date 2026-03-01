# Module 09 - Macros

Macros are one of Vim's most powerful features. A macro records a sequence of
keystrokes into a register and replays them on demand. This lets you automate
repetitive edits that are too complex for simple find-and-replace but not worth
writing a script for.

This is a priority module -- invest time here and macros will pay dividends
across every editing task you do.

---

## How Macros Work

1. **Record**: Press `q` followed by a register letter (e.g., `qa` to record
   into register `a`). Every keystroke is now being captured.
2. **Perform your edit**: Do the thing you want to repeat -- navigate, change
   text, yank, paste, whatever sequence of commands accomplishes one iteration.
3. **Stop recording**: Press `q` again.
4. **Replay**: Press `@a` to play the macro. Use `@@` to repeat the last played
   macro. Use a count like `5@a` to play it 5 times.

---

## Keybindings

| Key | Action |
|-----|--------|
| `q{register}` | Start recording macro into register (e.g., `qa`) |
| `q` | Stop recording |
| `@{register}` | Play macro from register (e.g., `@a`) |
| `@@` | Repeat last played macro |
| `{count}@{register}` | Play macro N times (e.g., `5@a`) |
| `"{register}p` | Paste macro content (to view/edit it) |
| `"{register}y` | Yank into register (to create macro by typing it) |
| `:reg {register}` | View register contents (e.g., `:reg a`) |
| `:'<,'>normal @a` | Apply macro to each line in visual selection |

---

## Key Concepts

### Consistent Starting Position

Always begin your macro with a motion that puts the cursor in a known position:
- `0` -- go to beginning of line
- `^` -- go to first non-blank character
- `$` -- go to end of line

Without this, the macro may behave differently depending on where your cursor
happens to be.

### Making Macros Repeatable

End your macro with `j` (move down one line) so you can replay it with a count
to process multiple consecutive lines. The pattern is:

```
qa       " start recording into register a
0        " go to start of line
...      " your edits
j        " move to next line
q        " stop recording
```

Then `10@a` processes the next 10 lines.

### Using Searches Inside Macros

Instead of relying on fixed column positions, use `f`, `t`, and `/` to find
the text you need. This makes macros resilient to varying line lengths:
- `f,` -- jump to the next comma
- `t"` -- jump to just before the next quote
- `/pattern<CR>` -- search for a pattern

### Recursive Macros

A macro can call itself to repeat until it fails (e.g., hits end of file):

```
qaq      " clear register a (record nothing)
qa       " start recording
...      " your edits
@a       " call self (recursive)
q        " stop recording
@a       " start the chain
```

The macro stops automatically when any command in it fails (like `j` at the
last line).

### Editing Macros

Since macros are just text stored in registers, you can edit them:

1. Paste the macro: `"ap` (paste register a)
2. Edit the text on the line
3. Yank it back: `0"ay$` (yank the line into register a)

This is useful when you recorded a macro but need to tweak one part without
re-recording the entire thing.

---

## Files in This Module

| File | Purpose |
|------|---------|
| `practice.txt` | 10 sections of increasing difficulty for macro exercises |
| `advanced_macros.txt` | 3 advanced exercises for complex macros |

---

## Exercises

### Section 1: Basic Repetition (practice.txt)

**Goal**: Add double quotes around each name.

1. Go to the first name ("John Smith"). Record a macro:
   `qa0i"<Esc>A"<Esc>jq`
   This goes to column 0, inserts a quote, goes to end, appends a quote, moves
   down. Play it with `7@a` for the remaining names.

### Section 2: Format Conversion (practice.txt)

**Goal**: Convert comma-separated items into bullet points (one per line).

2. Record a macro that finds the next `, `, replaces it with a newline and
   `- ` prefix. Think about how to handle the first item on each line (it needs
   a `- ` prefix too).

### Section 3: Line Numbering (practice.txt)

**Goal**: Add sequential numbers at the beginning of each line.

3. Start by manually typing `1. ` on the first line. Then record a macro that
   yanks the number, moves down, pastes, and increments with `<C-a>`. Replay
   for the remaining lines.

### Section 4: CamelCase to snake_case (practice.txt)

**Goal**: Convert camelCase variable names to snake_case.

4. Record a macro that finds the next uppercase letter in the variable name,
   inserts an underscore before it, and lowercases it. Hint: use `f` to find
   uppercase letters, or use a substitution command inside the macro.

### Section 5: Wrap in Function Call (practice.txt)

**Goal**: Wrap each line in `console.log("...")`.

5. Record: `qa0iconsole.log("<Esc>A")<Esc>jq` then replay with `5@a`.

### Section 6: CSV to Markdown Table (practice.txt)

**Goal**: Convert CSV rows into a markdown table format.

6. This is a multi-step exercise:
   - First line (header): replace commas with ` | ` and add `| ` prefix and
     ` |` suffix.
   - Second step: add a separator line (`|---|---|---|---|`).
   - Remaining lines: same comma-to-pipe transformation as the header.
   Record the row transformation as a macro, apply manually to the header,
   add the separator, then replay the macro on data rows.

### Section 7: HTML List Items (practice.txt)

**Goal**: Wrap each line in `<li>...</li>` tags.

7. Record: `qa0i<li><Esc>A</li><Esc>jq` and replay with `7@a`.

### Section 8: Getter/Setter Pairs (practice.txt)

**Goal**: From each property name, generate a getter and setter method.

8. For the line `name`, produce:
   ```
   def get_name(self):
       return self._name

   def set_name(self, value):
       self._name = value
   ```
   Record a macro that yanks the word, creates the getter/setter block, and
   moves to the next property name. This is a challenging one -- break it into
   smaller steps if needed.

### Section 9: JSON from Plain Lines (practice.txt)

**Goal**: Convert `key value` lines into JSON object entries.

9. Turn `username admin` into `"username": "admin",`. Record a macro using `f `
   to find the space between key and value.

### Section 10: Increasing Indent (practice.txt)

**Goal**: Each subsequent line should have one more level of indentation.

10. Try a recursive macro approach:
    - Record a macro that adds indentation (e.g., prepends two spaces), moves
      down, and calls itself.
    - The first line gets no extra indent, second gets 2 spaces, third gets 4,
      etc.
    - Hint: you may need to use a different approach -- add spaces, yank them,
      then paste incrementally.

### Section 11: Visual Mode Application

**Goal**: Apply a macro to a visual selection.

11. Record any simple macro (e.g., surround a line in parentheses). Then select
    multiple lines with `V` and a motion, and run `:'<,'>normal @a` to apply
    the macro to each selected line.

### Section 12: Editing a Macro

**Goal**: Modify a recorded macro without re-recording it.

12. Record a simple macro into register `b`. Then paste it with `"bp`, edit the
    text to change the behavior, and yank it back with `0"by$`. Replay `@b` to
    verify the edit worked.

### Section 13: Swap Arguments (advanced_macros.txt)

**Goal**: Swap the first two arguments in each function call.

13. Record a macro that navigates inside the parentheses, selects the first
    argument, cuts it, moves past the second argument, and pastes. Apply to
    all five lines.

### Section 14: Extract Variables (advanced_macros.txt)

**Goal**: Extract inline string arguments into variables.

14. This requires a macro that copies the string values, creates variable
    assignments above the line, and replaces the inline strings with variable
    names. Work through one line manually first, then record the macro.

### Section 15: Key-Value to Dict (advanced_macros.txt)

**Goal**: Convert key/value pairs into Python dictionary entries.

15. Each pair spans two lines (`key: X` and `value: Y`). Record a macro that
    reads both lines, combines them into `"X": "Y",`, deletes the original
    lines, and moves to the next pair. Handle the blank lines between pairs.

---

## Tips

- If a macro goes wrong, press `u` to undo all changes made by that macro
  replay (Neovim undoes the entire macro as a single operation).
- Start simple. Get a macro working on one line before trying to make it
  repeatable or recursive.
- Use `:reg a` to inspect what is in register `a` if a macro is not behaving
  as expected.
- Macros and `.` (dot repeat) complement each other. Use `.` for simple single-
  command repeats, macros for multi-command sequences.
- The `@:` command repeats the last Ex command, which is different from `@@`.
  Do not confuse them.
