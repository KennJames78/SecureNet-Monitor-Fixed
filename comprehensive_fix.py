import re

with open('app.py', 'r') as f:
    content = f.read()

# Fix the specific pattern where .format is outside the parenthesis
# Pattern: """format(days)) should be """.format(days))
content = re.sub(r'"""format\(([^)]+)\)\)', r'""".format(\1))', content)

with open('app.py', 'w') as f:
    f.write(content)

print("Applied comprehensive fix")
