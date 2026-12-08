import re

text = "My name is thisanda prasanjana"
pattern = "My"

match = re.match(pattern, text) # Search for the pattern at the beginning of the string
if match:
    print("Match found:", match.group())
else:
    print("No match found")