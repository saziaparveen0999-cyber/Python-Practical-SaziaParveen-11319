# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re


def mask_sensitive(text):
    def mask_email(match):
        user, domain = match.group(0).split("@")
        return user[0] + "*" * (len(user) - 1) + "@" + domain

    def mask_phone(match):
        phone = match.group(0)
        return "*" * (len(phone) - 4) + phone[-4:]

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", mask_email, text)
    text = re.sub(r"\b\d{10}\b", mask_phone, text)
    return text


def analyse_text(paragraph):
    words = paragraph.split()
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special = len(paragraph) - upper - lower - digits - spaces

    clean_words = [re.sub(r"[^A-Za-z0-9]", "", w) for w in words]
    palindromes = sorted({w for w in clean_words
                          if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in clean_words if w]

    print("\n------ TEXT REPORT ------")
    print(f"Word count      : {len(words)}")
    print(f"Sentence count  : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase : {upper}")
    print(f"  Lowercase : {lower}")
    print(f"  Digits    : {digits}")
    print(f"  Special   : {special}")
    print(f"  Spaces    : {spaces}")
    print(f"Palindrome words: {palindromes if palindromes else 'None'}")
    print(f"Reversed words  : {' '.join(reversed_words)}")
    print(f"Masked preview  : {mask_sensitive(paragraph)}")


def check_password(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has uppercase AND lowercase",
         any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Has a digit", any(c.isdigit() for c in pwd)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    print("\n------ PASSWORD AUDIT ------")
    for name, passed in rules:
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}")
        if passed:
            score += 1

    label = "Weak" if score <= 2 else "Medium" if score <= 4 else "Strong"
    print(f"Strength score: {score}/5 ({label})")


def main():
    paragraph = input("Enter a paragraph: ")
    password = input("Enter a candidate password: ")
    analyse_text(paragraph)
    check_password(password)


if __name__ == "__main__":
    main()
