def fun(email):

    email_index = email.find("@")
    dot_index = email.find(".")

    username = email[:email_index]
    website = email[email_index+1:dot_index]
    extension = email[dot_index+1:]
    

    for i in range(len(username)):
        if not ((ord(username[i]) >= 65 and ord(username[i]) <= 90) or (ord(username[i]) >= 97 and ord(username[i]) <= 122) or(ord(username[i]) >= 48 and ord(username[i]) <= 57) or (ord(username[i]) == 45) or (ord(username[i]) == 95)):
            return False

   
    for i in range(len(website)):
        if not ((ord(website[i]) >= 65 and ord(website[i]) <= 90) or (ord(website[i]) >= 97 and ord(website[i]) <= 122) or(ord(website[i]) >= 48 and ord(website[i]) <= 57)):
            return False

    # Check extension
    if len(extension) > 3:
        return False

    for i in range(len(extension)):
        if not ((ord(extension[i]) >= 65 and ord(extension[i]) <= 90) or(ord(extension[i]) >= 97 and ord(extension[i]) <= 122)):
            return False

    return True


"""
n = int(input())
emails = []

for i in range(n):
    emails.append(input())

print(sorted(filter(fun, emails)))
"""



email = input("Enter email: ")

if fun(email):
    print("Valid Email")
else:
    print("Invalid Email")