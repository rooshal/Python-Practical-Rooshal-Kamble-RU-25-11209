# Unit 1 - Q1.2: Text analysis and password audit
import re
text = input("Enter a paragraph: ")
password = input("Enter a password to audit: ")
words = re.findall(r"\\b[\\w']+\\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("Words:", len(words), "Sentences:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Palindrome words:", [w for w in words if len(w)>1 and w.lower()==w.lower()[::-1]])
rules = {
 "At least 10 characters": len(password)>=10,
 "Upper and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
 "Contains digit": any(c.isdigit() for c in password),
 "Contains symbol": any(not c.isalnum() and not c.isspace() for c in password),
 "No spaces": not any(c.isspace() for c in password)
}
for rule, ok in rules.items(): print(("PASS" if ok else "FAIL"), "-", rule)
print("Score:", sum(rules.values()), "/ 5")
