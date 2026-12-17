# Name: Ansh Tiwari
# ERP ID: RU-25-10235
# Unit: 1
# Question Number: 1.2

import re
import string


def mask_token(token):
    """Mask emails and phone numbers using slicing while preserving punctuation."""
    lead = token[:len(token) - len(token.lstrip(string.punctuation))]
    trail = token[len(token.rstrip(string.punctuation)):]
    core = token.strip(string.punctuation)

    if "@" in core and "." in core:
        user, domain = core.split("@", 1)
        return lead + user[:2] + "*" * max(len(user) - 2, 1) + "@" + domain + trail

    digits = "".join(ch for ch in core if ch.isdigit())
    if len(digits) >= 10:
        return lead + "*" * (len(digits) - 3) + digits[-3:] + trail

    return token


def text_report(text):
    print("\n----- TEXT FORENSICS REPORT -----")
    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = [s.strip() for s in re.split(r"[.!?]+(?=\s|$)", text.strip()) if s.strip()]
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {len(sentences)}")

    upper = lower = digits = special = spaces = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    print("Character breakdown:")
    print(f"  Uppercase : {upper}")
    print(f"  Lowercase : {lower}")
    print(f"  Digits    : {digits}")
    print(f"  Special   : {special}")
    print(f"  Spaces    : {spaces}")

    palins = sorted({w.lower() for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print(f"Palindrome words : {palins if palins else 'None'}")
    print(f"Reversed words   : {[w[::-1] for w in words]}")
    masked = " ".join(mask_token(t) for t in text.split())
    print(f"Masked preview   : {masked}")


def password_audit(pwd):
    print("\n----- PASSWORD POLICY AUDIT -----")
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has both upper and lower case", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(c in string.punctuation for c in pwd)),
        ("Contains no spaces", " " not in pwd),
    ]
    score = 0
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        if ok:
            score += 1
    labels = {0: "Very Weak", 1: "Very Weak", 2: "Weak", 3: "Fair", 4: "Strong", 5: "Very Strong"}
    print(f"Strength score: {score}/5 ({labels[score]})")


def main():
    text = input("Enter a multi-word paragraph: ")
    while not text.strip():
        text = input("Paragraph cannot be empty. Enter again: ")
    pwd = input("Enter a candidate password: ")
    text_report(text)
    password_audit(pwd)


if __name__ == "__main__":
    main()
