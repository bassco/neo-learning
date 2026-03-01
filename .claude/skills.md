# Skills

## add-module

Add a new training module to the program.

### Steps
1. Determine the next module number from existing directories
2. Create a new directory `{number}-{module-name}/`
3. Create `README.md` with: Overview, Keybindings table, Numbered exercises
4. Create appropriate practice files for the plugin being taught
5. Add the module to `MENU.md` with a checkbox and link
6. Add the module to `README.md` modules table
7. Update `CLAUDE.md` plugin mapping table
8. Commit to `main` branch

## reset-module

Reset a module's practice files to their original state.

### Steps
1. Ask which module to reset
2. Run `git checkout main -- {module-directory}/`
3. Confirm the files have been restored

## check-progress

Show training progress.

### Steps
1. Read `MENU.md` and report which modules are checked off
2. Show a summary of completed vs remaining modules
