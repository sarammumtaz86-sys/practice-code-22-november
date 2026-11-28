users = []  

while True:11
    print("1. Register  2. Login  3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        passw = input("Password: ")
        phone = input("Phone: ")


        phlewala = False
        for u in users:
            if u[1] == email:
                phlewala = True

        if phlewala:
            print("Pehle se Register hai!")
        else:
            users.append([name, email, passw, phone])
            print("Ho gaya Register!")

    elif choice == "2":
        email = input("Email: ")
        passw = input("Password: ")

        mil_gaya = False
        for u in users:
            if u[1] == email and u[2] == passw:
                print("Welcome", u[0])
                mil_gaya = True
        if not mil_gaya:
            print("Pehle Register karo!")

    elif choice == "3":
        break