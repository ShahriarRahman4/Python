import re

text = "1 is the special characters"
pattern ="^1"

a= re.findall(pattern,text)


if a:
    print("YES, 1 is speacial charecter")
else:
    print("No, 1 is not special charecter")
