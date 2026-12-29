text = input("Enter text: ")

cleaned = ""
for ch in text.lower():
    if ch.isalnum():
        cleaned += ch

is_palindrome = True
for i in range(len(cleaned) // 2):
    if cleaned[i] != cleaned[-1 - i]:
        is_palindrome = False
        break

if is_palindrome:
    print("Palindrome")
else:
    print("Not a palindrome")