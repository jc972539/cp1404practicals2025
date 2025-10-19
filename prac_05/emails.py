"""
Emails
Estimate: 35 minutes
Actual: 50 minutes
"""

email_to_name = {}

email = input("Email: ")
username = (email.split("@"))[0]
if "." in username:
    name = (" ".join(username.split("."))).title()
else:
    name = username.title()
while email != "":
    is_name_correct = input(f"Is your name {name}? (Y/n) ").upper()
    if is_name_correct == "" or is_name_correct == "Y":
        email_to_name.update({email: name})
    else:
        name = input("Name: ")
        email_to_name.update({email: name})
    email = input("Email: ")
    username = (email.split("@"))[0]
    if "." in username:
        name = (" ".join(username.split("."))).title()
    else:
        name = username.title()

print()
for key, value in email_to_name.items():
    print(f"{key} ({value})")
