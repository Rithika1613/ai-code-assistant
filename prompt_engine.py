def generate_prompt(user_input):
    return f"""
You are an expert software engineer.

Generate clean, efficient, and industry-standard code.

Task:
{user_input}

Provide:
1. Complete code
2. Explanation
3. Time Complexity
4. Best Practices
"""


def explain_prompt(code):
    return f"""
Explain the following code step-by-step in simple language:

{code}
"""


def debug_prompt(code):
    return f"""
Find all bugs in the following code.

Provide:
1. Bug explanation
2. Corrected code

Code:
{code}
"""


def optimize_prompt(code):
    return f"""
Optimize the following code.

Provide:
1. Optimized code
2. Explanation of improvements
3. Time complexity comparison

Code:
{code}
"""