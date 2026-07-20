password=input('enter your Access key : ' )
if password=="1234":
    print("Logged in successfully")
    seurity_level=int(input("Enter your seurity_level :" ))
    if seurity_level<5 and seurity_level>=0:
     position=input('Enter your position : ' ).upper()
     if position=="VIEWER":
       print("Mode:Read Only.You can only watch the network")
     elif position=="SUPPORT":
      print('Mode:Restart Only. You can only restart routers')
     else:
      print("Unknown Role! Logging out")
    elif seurity_level>=5:
       print("Welcome Super Admin! Full Control Granted")
    else:
         print("Suspicious Activity detected! IP Blacklisted")
else:
    print("Access Denied: Invalid Key!")
    