email = str(input("enter email:"))
ascii_values=[ord(char) for char in email]
length = len(ascii_values)

mail_index = email.find("@")
dot_index = email.find(".")
username = ascii_values[:mail_index]
website = ascii_values[mail_index+1:dot_index]
extension = ascii_values[dot_index+1:]

#checking if there is only one "." and "@"
if (email.count(".") == 1) & (email.count("@") == 1):
    val_2 = True
#checking to see if all the remaining characters are alphanumeric
for i in range((int(length))):
    x = int(ascii_values[i])
    #print(x)
    if ((65<=x<=90) or (97<=x<=122) or (48<=x<=57) or (x==45) or (x == 95)):
        val_1 = True
    #checking if the extension is 3 characters long
    if len(extension)<=3:
        val_3=True
False   

if (val_2) & (val_1) & (val_3) ==True:
   print("Yes a Email")
else:
    print("No")
