# EXERCISE FILE - Contains intentional issues for LSP practice
# Use these exercises to practice LSP navigation and diagnostics

from models import User, UserRole, Article

# Exercise 1: Use gd (go to definition) on UserRole to jump to its definition in models.py
# Exercise 2: Use gr (references) on User to see everywhere it's used across files
# Exercise 3: Use K (hover) on has_permission to see its signature and docstring

def exercise_type_errors():
    """These have intentional type issues - use ]d to find diagnostics"""
    # This should show a type error - wrong argument type
    user = User(id="not_a_number", username="test", email="test@test.com", role=UserRole.ADMIN)

    # This should show a type error - missing required arguments
    incomplete_user = User(id=1)

    # This should show a type error - wrong enum value
    bad_role = User(id=2, username="test2", email="t@t.com", role="admin")

    return user

def exercise_unused_imports():
    """Exercise 4: Use <leader>ca (code action) to organize imports"""
    # Article is imported above but not used in this function
    # Use code actions to remove unused imports
    import json
    import os
    import sys

    return "hello"

def exercise_rename():
    """Exercise 5: Use <leader>cr to rename 'calculate_stats' to 'compute_statistics'"""
    def calculate_stats(numbers):
        total = sum(numbers)
        count = len(numbers)
        average = total / count if count > 0 else 0
        return {"total": total, "count": count, "average": average}

    result = calculate_stats([1, 2, 3, 4, 5])
    print(calculate_stats([10, 20, 30]))
    return result

def exercise_extract():
    """Exercise 6: Use <leader>ss to list all symbols in this file"""
    """Exercise 7: Use <leader>sS to search for 'slugify' across the workspace"""
    pass

# Exercise 8: Use <leader>cf to format this poorly-formatted code
def badly_formatted(  x,y,   z ):
    result=x+y+z
    if result>10:
        return    result*2
    else:
            return result
