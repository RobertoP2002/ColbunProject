import re

# Read the file
with open(r'c:\Users\rober\Desktop\Ultima versi0on\colbunproject\colbunprojectApp\views.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all occurrences of 'colbunApp.' with 'colbunprojectApp.'
new_content = content.replace("'colbunApp.", "'colbunprojectApp.")

# Write back
with open(r'c:\Users\rober\Desktop\Ultima versi0on\colbunproject\colbunprojectApp\views.py', 'w', encoding='utf-8') as f:
    f.write(new_content)

# Count replacements
count = content.count("'colbunApp.")
print(f"Fixed {count} permission_required decorators")
print("Changed 'colbunApp.' to 'colbunprojectApp.'")
