username = input("Please enter your username: ")
password = "paswwordtest07"
userpswd = input("Put your password: ")

if userpswd == password:
    print("log succ")

    download = input("If you want to download the data, please type 'y', eather type 'n': ")
    userdatapositive = "y"
    userdatanegative = "n"

    if download == userdatapositive:
        print("download will start right now !")
    else:
        print("program will close soon.")
else:
    print("password wrong, please try again.")