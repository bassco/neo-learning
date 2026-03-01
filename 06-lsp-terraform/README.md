# Module 06 — LSP with Terraform

## Overview

Language Server Protocol (LSP) is one of neovim's most powerful features. It
gives you IDE-grade functionality — go to definition, find references, hover
documentation, rename across files, diagnostics, code actions, and formatting
— all inside your terminal editor.

In this module you will practice LSP features using Terraform (HCL) files.
Your LazyVim config includes `terraformls` (the official Terraform language
server), along with `telescope-terraform-doc` and `telescope-terraform`
extensions for browsing provider docs and resources directly from telescope.

The practice files define a realistic AWS infrastructure: a VPC with subnets,
security groups, an EC2 instance, an S3 bucket, an RDS database, and IAM
roles. The `exercises.tf` file contains intentional errors for you to find
and fix using LSP diagnostics.

---

## LSP Keybindings

### Navigation

| Keybinding   | Action                                                |
| ------------ | ----------------------------------------------------- |
| `gd`         | Go to definition (jump to where a variable is defined)|
| `gr`         | Find all references (where is this used?)             |
| `gI`         | Go to implementation                                  |
| `gy`         | Go to type definition                                 |

### Documentation

| Keybinding   | Action                                                |
| ------------ | ----------------------------------------------------- |
| `K`          | Hover documentation (show docs for resource/attribute)|
| `gK`         | Signature help                                        |

### Actions

| Keybinding     | Action                                              |
| -------------- | --------------------------------------------------- |
| `<leader>ca`   | Code action (quick fixes, refactors)                |
| `<leader>cr`   | Rename symbol (across all files)                    |
| `<leader>cf`   | Format file                                         |

### Diagnostics

| Keybinding     | Action                                              |
| -------------- | --------------------------------------------------- |
| `]d`           | Jump to next diagnostic                             |
| `[d`           | Jump to previous diagnostic                         |
| `]e`           | Jump to next error                                  |
| `[e`           | Jump to previous error                              |
| `]w`           | Jump to next warning                                |
| `[w`           | Jump to previous warning                            |
| `<leader>cd`   | Line diagnostics (show full error message)          |

---

## Snippet Usage

Snippets let you expand shorthand prefixes into full code templates. In
LazyVim, snippets come from `friendly-snippets` and are triggered through
the completion menu.

### How to use snippets

1. Start typing a snippet prefix (e.g., `resource`, `variable`, `output`).
2. The completion menu appears — look for the snippet icon.
3. Press `<CR>` or `<Tab>` to expand the snippet.
4. The cursor lands on the first placeholder. Type your value.
5. Press `<Tab>` to jump to the next placeholder.
6. Press `<S-Tab>` to jump back to the previous placeholder.

### Common Terraform snippet prefixes

| Prefix       | Expands to                        |
| ------------ | --------------------------------- |
| `resource`   | `resource "type" "name" { ... }`  |
| `variable`   | `variable "name" { ... }`         |
| `output`     | `output "name" { ... }`           |
| `data`       | `data "type" "name" { ... }`      |
| `module`     | `module "name" { ... }`           |
| `locals`     | `locals { ... }`                  |
| `provider`   | `provider "name" { ... }`         |
| `terraform`  | `terraform { ... }`               |

---

## Terraform Telescope Extensions

Your config includes two telescope extensions for Terraform:

### `:Telescope terraform_doc`

Browse Terraform provider documentation without leaving neovim. You can
search for any resource type (e.g., `aws_lambda_function`, `aws_s3_bucket`)
and open its documentation.

### `:Telescope terraform`

Browse all Terraform resources defined in your current configuration. This
gives you a quick way to jump between resources in a large config.

---

## Exercises

Open the Terraform files in this directory and work through each exercise.
Make sure `terraformls` is running (check with `:LspInfo`).

### Exercise 1 — Verify LSP is active
Open `main.tf`. Run `:LspInfo` to confirm that `terraformls` is attached to
the buffer. You should see the server name and its status.

### Exercise 2 — Go to definition
In `main.tf`, find `var.aws_region` in the provider block. Place your cursor
on it and press `gd`. You should jump to its definition in `variables.tf`.

### Exercise 3 — Find all references
In `variables.tf`, place your cursor on `project_name` and press `gr`. A
telescope window should show every file and line that references this
variable.

### Exercise 4 — Hover documentation
In `main.tf`, place your cursor on `aws_vpc` and press `K`. A floating
window shows the documentation for the VPC resource type. Try it on
`aws_instance`, `aws_s3_bucket`, and `aws_db_instance` as well.

### Exercise 5 — Navigate diagnostics
Open `exercises.tf`. Press `]d` to jump to the first diagnostic. Press
`<leader>cd` to see the full error message. Continue pressing `]d` to visit
all diagnostics in the file.

### Exercise 6 — Fix a missing variable
In `exercises.tf`, the `aws_s3_bucket.logs` resource references
`var.missing_variable`, which does not exist. Use `gd` to confirm it has no
definition. Then open `variables.tf` and add a new variable called
`missing_variable` with type `string` and default `"archive"`.

### Exercise 7 — Find references across files
In `exercises.tf`, place your cursor on `aws_vpc.main` and press `gr`. See
all the places in `main.tf` that reference this VPC. Navigate to one of the
results.

### Exercise 8 — Format a file
Open `exercises.tf`. Make some whitespace changes (add extra spaces or
misalign equals signs). Then press `<leader>cf` to format the file with
`terraform fmt`.

### Exercise 9 — Add a resource using snippets
In `exercises.tf`, go to the Exercise 3 comment area. Type `resource` and
wait for the completion menu. Select the snippet and press `<Tab>` to expand.
Fill in `aws_cloudwatch_log_group` as the type and `app` as the name. Add
attributes: `name = "/app/${var.project_name}/${var.environment}"` and
`retention_in_days = 30`.

### Exercise 10 — Add a variable using snippets
In `variables.tf`, go to the end of the file. Type `variable` and expand the
snippet. Create a variable called `log_retention_days` of type `number` with
default `30` and a description.

### Exercise 11 — Rename a symbol
Place your cursor on `var.project_name` anywhere in `main.tf`. Press
`<leader>cr` and rename it to `app_name`. Observe that the LSP renames it
across all files that reference it.

### Exercise 12 — Browse provider docs with telescope
Run `:Telescope terraform_doc`. Search for `aws_lambda_function` and read
the documentation. Try searching for `aws_iam_policy` as well.

### Exercise 13 — Browse resources with telescope
Run `:Telescope terraform`. Browse all the resources defined across
`main.tf` and `exercises.tf`. Select one to jump directly to it.

### Exercise 14 — Explore outputs
Open `outputs.tf`. Use `gd` on `aws_vpc.main.id` to jump to the VPC
resource definition. Use `gr` on `aws_instance.web` to see where the web
instance is referenced.

---

## Tips

- If LSP is not working, run `:LspInfo` to check server status. Make sure
  `terraform-ls` is installed (`brew install hashicorp/tap/terraform-ls` on
  macOS or via Mason in neovim with `:MasonInstall terraform-ls`).
- Run `terraform init` in the module directory if the language server needs
  provider schemas. Some hover docs require initialized providers.
- You can format on save by default in LazyVim. If you want to toggle it,
  use `:LazyFormat` or check your `options.lua`.
- The `]d` and `[d` motions accept a count: `3]d` jumps three diagnostics
  forward.
