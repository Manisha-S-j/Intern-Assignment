
# // Create a strong code for password authentication using python.




while True: 
#s1 - input the password from the user
  password = input("Enter your password: ")
#s2 - check the length of the password
  if len(password) < 8:
    print("Password must be at least 8 characters long.")
#s3 - check for uppercase, lowercase, digit and special character
  elif not any(char.isupper() for char in password):
    print("Password must contain at least one uppercase letter.")
  elif not any(char.islower() for char in password):
    print("Password must contain at least one lowercase letter.")
  elif not any(char.isdigit() for char in password):
    print("Password must contain at least one digit.")
  elif not any(not char.isalnum() for char in password):
    print("Password must contain at least one special character.")  
  else:
    print("Password is strong.")  
    break

attempts = 3

while attempts > 0:
    login = input("Enter your password to login: ")

    if login == password:
        print("Access Granted ✅")
        break
    else:
        attempts -= 1
        print(f"Incorrect password. Attempts left: {attempts}")

if attempts == 0:
    print("Access Denied ❌ Too many failed attempts.")



while True:
    psrd = input("Enter password: ")


    if len(psrd) < 8:
        print("enter atleast 8 characters ")
    elif not any(char.isupper() for char in psrd) :
        print("Enter atleast 1 uppercase letter")
    elif not any (char.islower() for char in psrd):
        print("Enter atleast 1 lowercase letter")
    elif not any(char.isdigit() for char in psrd):
        print("Enter atleast 1 digit")
    elif not any(char.isalnum() for char in psrd):
        print("Enter atleast 1 special character")
    else:
        print("Password is strong")
        break

atmpt = 3
while atmpt > 0:
    attempt = input("Enter password to login: ")
    if attempt == psrd : 
        print("Correct password, access de diya jaye")
        break
    else:
         attempt -= 1
         print(f"Incorrect password. Attempts left: {atmpt}")
if atmpt == 0:
    print("galath jawab")


