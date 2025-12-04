import random

def generate_password():
    MAX_LEN = 12 

    digits = ['0','1','2','3','4','5','6','7','8','9']
    lowercase = ['a','b','c','d','e','f','g','h','i','j','k','m','n','o','p','q',
                 'r','s','t','u','v','w','x','y','z']
    uppercase = ['A','B','C','D','E','F','G','H','I','J','K','M','N','O','P','Q',
                 'R','S','T','U','V','W','X','Y','Z']
    symbols = ['@','#','$','%','=',':', '?','.', '/', '|','~','>','*','(',')','<']

    combined = digits + lowercase + uppercase + symbols

    password = ""
    password += random.choice(digits)
    password += random.choice(lowercase)
    password += random.choice(uppercase)
    password += random.choice(symbols)

    while len(password) < MAX_LEN:
        password += random.choice(combined)

    password_list = []

    for ch in password:
        password_list.append(ch)

    for i in range(len(password_list)):
        j = random.randint(0, len(password_list)-1)
   
        temp = password_list[i]
        password_list[i] = password_list[j]
        password_list[j] = temp

    final_password = ""
    for ch in password_list:
        final_password += ch

    return final_password

print("Generated Password:", generate_password())
