"""
Emails
Estimate: 35 minutes
Actual: 50 minutes
"""


def main():
    """Store email and name in dictionary, and print it."""
    email_to_name = {}
    email = get_email()
    name = return_name(email)
    while email != "":
        is_name_correct = input(f"Is your name {name}? (Y/n) ").upper()
        if is_name_correct == "" or is_name_correct == "Y":
            email_to_name.update({email: name})
        else:
            name = input("Name: ")
            email_to_name.update({email: name})
        email = get_email()
        name = return_name(email)
    print()
    print_dictionary(email_to_name)


def get_email():
    """Get email from user and return it."""
    email = input("Email: ")
    return email


def return_name(email):
    """Return name from email."""
    username = (email.split("@"))[0]
    if "." in username:
        name = (" ".join(username.split("."))).title()
    else:
        name = username.title()
    return name


def print_dictionary(email_to_name):
    """Print dictionary."""
    for key, value in email_to_name.items():
        print(f"{value} ({key})")


main()
