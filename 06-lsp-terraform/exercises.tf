# EXERCISE FILE - This file contains intentional errors for LSP practice
# Use ]d and [d to navigate between diagnostics
# Use <leader>cd to see the full error message
# Use K to hover and read documentation

# Exercise 1: This resource references a variable that doesn't exist
# Use gd on var.missing_variable to see that it has no definition
# Then create the variable in variables.tf
resource "aws_s3_bucket" "logs" {
  bucket = "${var.project_name}-${var.missing_variable}-logs"

  tags = {
    Name        = "Log Bucket"
    Environment = var.environment
  }
}

# Exercise 2: This security group references a VPC that doesn't exist here
# Use gr on aws_vpc.main to find all references across files
resource "aws_security_group" "app" {
  name_prefix = "app-"
  vpc_id      = aws_vpc.main.id
  description = "Application security group"

  ingress {
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/16"]
  }
}

# Exercise 3: Add a new resource using snippets
# Type "resource" and use Tab to expand the snippet
# Create an aws_cloudwatch_log_group for the application
# It should reference var.project_name and var.environment

# Exercise 4: Add a new variable using snippets
# Type "variable" and use Tab to expand
# Create a variable called "log_retention_days" of type number with default 30

# Exercise 5: Use K (hover) on different resource types to read their documentation
# Try hovering over: aws_instance, aws_s3_bucket, aws_security_group

# Exercise 6: Use <leader>cr to rename var.project_name to var.app_name
# across all files (this will use LSP rename)

# Exercise 7: Use the Terraform telescope extensions
# :Telescope terraform_doc — search for "aws_lambda_function" documentation
# :Telescope terraform — browse all resources defined in this config
