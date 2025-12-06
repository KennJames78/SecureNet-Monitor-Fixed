import re

with open('app.py', 'r') as f:
    content = f.read()

# Replace all malformed triple quotes
content = content.replace('"""")', '""")')
content = content.replace('""""format', '""".format')

with open('app.py', 'w') as f:
    f.write(content)

print("Fixed app.py")
