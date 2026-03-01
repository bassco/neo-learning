# Module 11 - Vim-test and Tmux

## Overview

Running tests without leaving your editor is one of the biggest productivity
wins in a development workflow. Your config uses **vim-test** with the **vimux**
strategy, which means tests run in a tmux pane right next to your editor.

You stay in your code. The test output appears beside it. No alt-tabbing, no
switching terminals.

---

## Prerequisites

You must be running Neovim **inside a tmux session** for the vimux strategy
to work. If you are not in tmux, start one:

```bash
tmux new-session -s dev
nvim .
```

If you are already in tmux, you are good to go. Vimux will automatically
create a split pane for test output.

---

## Keybindings

| Key          | Action                                            |
|--------------|---------------------------------------------------|
| `<leader>t`  | **TestNearest** -- run the test under the cursor  |
| `<leader>T`  | **TestFile** -- run all tests in the current file |
| `<leader>a`  | **TestSuite** -- run the entire test suite        |
| `<leader>l`  | **TestLast** -- re-run the last test              |
| `<leader>g`  | **TestVisit** -- jump to the test file for the current source (or vice versa) |

---

## How It Works

1. **TestNearest** (`<leader>t`): vim-test looks at your cursor position and
   finds the nearest test function or method. It constructs the right command
   (e.g., `pytest test_calculator.py::TestBasicOperations::test_add`) and sends
   it to the tmux pane.

2. **TestFile** (`<leader>T`): Runs the entire file's tests regardless of cursor
   position (e.g., `pytest test_calculator.py`).

3. **TestSuite** (`<leader>a`): Runs the entire project test suite
   (e.g., `pytest`).

4. **TestLast** (`<leader>l`): Re-runs whatever test command was last executed.
   Extremely useful -- make a fix, then `<leader>l` to see if it passes now.

5. **TestVisit** (`<leader>g`): Jumps between source and test files. If you are
   in `calculator.py`, it opens `test_calculator.py`, and vice versa.

---

## Vimux Integration

The vimux strategy sends test commands to a tmux pane:

- If no pane exists, vimux creates a vertical split (your editor stays on the
  left, tests on the right).
- The pane stays open between runs so you can scroll through output.
- If you close the pane, vimux creates a new one on the next test run.

Useful vimux commands (not mapped by default, but available):

| Command               | Action                              |
|-----------------------|-------------------------------------|
| `:VimuxPromptCommand` | Run any command in the tmux pane    |
| `:VimuxRunLastCommand`| Re-run the last tmux pane command   |
| `:VimuxCloseRunner`   | Close the tmux test pane            |
| `:VimuxZoomRunner`    | Zoom into the test output pane      |
| `:VimuxInspectRunner` | Enter copy-mode in the runner pane  |

---

## Tips

- **Cursor position matters for TestNearest**: Make sure your cursor is inside
  or on the line of the test function you want to run.
- **Use TestFile when in doubt**: If TestNearest picks the wrong test, `<leader>T`
  runs them all.
- **TestLast is your best friend**: The edit-test cycle becomes: fix code,
  `<leader>l`, check output, repeat.
- **Scroll test output**: The tmux pane supports scrolling. Use tmux copy mode
  (usually `Ctrl-b [`) to scroll up through long test output.
- **Different test runners**: vim-test auto-detects the test framework. It works
  with pytest, unittest, jest, mocha, go test, rspec, and many more.

---

## Exercises

### Exercise 1: Run a single test
Open `test_calculator.py`. Place your cursor inside the `test_add` method.
Press `<leader>t` to run just that one test. Observe the tmux pane output.

### Exercise 2: Run all tests in a file
Stay in `test_calculator.py`. Press `<leader>T` to run all tests in the file.
Compare the output to Exercise 1 -- you should see all tests running.

### Exercise 3: Run the full test suite
Press `<leader>a` to run the entire test suite. The output should show all
test classes and methods.

### Exercise 4: Re-run the last test
Make a small change to `calculator.py` (e.g., change `a + b` to `a - b` in the
`add` function). Save the file. Press `<leader>l` to re-run the last test.
You should see failures. Fix the code back and `<leader>l` again.

### Exercise 5: Jump between source and test
Open `calculator.py`. Press `<leader>g` to jump to the test file. Press
`<leader>g` again to jump back. This works because vim-test follows naming
conventions (file.py <-> test_file.py).

### Exercise 6: Test a specific class
Place your cursor on the `class TestAdvancedOperations` line. Press `<leader>t`.
vim-test should run just the tests in that class.

### Exercise 7: Introduce a bug and fix it
1. Open `calculator.py`
2. Change the `is_prime` function to always return `True`
3. Save and press `<leader>T` in the test file (or `<leader>l`)
4. Read the test output to understand which tests failed
5. Fix the bug and re-run with `<leader>l`

### Exercise 8: Use the tmux pane
After running a test, use `Ctrl-b [` to enter tmux copy-mode in the test
output pane. Scroll up and down to review output. Press `q` to exit copy-mode.
