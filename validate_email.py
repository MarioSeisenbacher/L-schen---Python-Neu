"""
Docstring for validate_email

Ich Jakob Lonauer bin der Author dieses Files.
"""

import re

def validate_email(email):
    # Regular expression for validating an Email
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # If the string matches the regular expression, it's a valid email
    if re.match(regex, email):
        return True
    else:
        return False
    
if __name__ == "__main__":
    email = input("Enter an email address to validate: ")
    if validate_email(email):
        print("The email address is valid.")
    else:
        print("The email address is invalid.")
