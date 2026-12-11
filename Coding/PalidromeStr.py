text = "          Madam"
clean_text = text.strip().lower()

if clean_text == clean_text[::-1]:
     print("Palindrome!")

else:
    print("Not Palindrome!")