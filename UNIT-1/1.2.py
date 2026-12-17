# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 1
# Question    : 1.2 - Text Forensics & Password Policy Auditor

import string

paragraph = input("Enter a multi-word paragraph: ").strip()
while len(paragraph.split()) < 2:
    paragraph = input("Please enter at least two words: ").strip()
password = input("Enter a candidate password: ")

words = paragraph.split()
clean_words = []
sentences = 0

for word in words:
    if word.endswith((".", "!", "?")):
        sentences += 1
    clean = word.strip(string.punctuation)
    if clean:
        clean_words.append(clean)

# Count the last sentence if it has no ending punctuation
if not paragraph.endswith((".", "!", "?")):
    sentences += 1

# Character breakdown
upper = lower = digits = special = spaces = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    elif not ch.isalnum():
        special += 1

# Palindrome words and reversed words
palindromes = []
reversed_words = []
for word in clean_words:
    small = word.lower()
    if len(small) > 1 and small == small[::-1] and small not in palindromes:
        palindromes.append(small)
    reversed_words.append(word[::-1])

# Masked preview of emails and phone numbers
masked = []
for word in words:
    item = word.strip(string.punctuation)
    number = item.replace("-", "")
    if item.count("@") == 1 and "." in item.split("@")[1]:
        user, domain = item.split("@")
        visible = 2 if len(user) > 2 else 1
        hidden = user[:visible] + "*" * (len(user) - visible)
        masked.append(item + "  ->  " + hidden + "@" + domain)
    elif number.isdecimal() and 10 <= len(number) <= 13:
        masked.append(item + "  ->  " + "*" * (len(number) - 4) + number[-4:])

# Password rules
has_upper = has_lower = has_digit = has_symbol = False
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalnum() and not ch.isspace():
        has_symbol = True

rules = (
    ("Length is at least 10", len(password) >= 10),
    ("Has mixed case", has_upper and has_lower),
    ("Has a digit", has_digit),
    ("Has a symbol", has_symbol),
    ("Has no spaces", " " not in password),
)

# Report
print("\n========== TEXT FORENSICS REPORT ==========")
print("Word count     :", len(clean_words))
print("Sentence count :", sentences)
print("Uppercase      :", upper)
print("Lowercase      :", lower)
print("Digits         :", digits)
print("Special symbols:", special)
print("Spaces         :", spaces)
print("Palindrome words:", ", ".join(palindromes) if palindromes else "None")
print("Reversed words  :", " ".join(reversed_words))

print("\nMasked preview:")
if masked:
    for line in masked:
        print(" ", line)
else:
    print("  No email or phone number found.")

print("\n========== PASSWORD POLICY AUDIT ==========")
score = 0
for rule, passed in rules:
    print(f"{rule:<25}: {'PASS' if passed else 'FAIL'}")
    if passed:
        score += 1
print(f"Strength score: {score}/5")