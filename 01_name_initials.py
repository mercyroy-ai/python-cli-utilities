name = input("Enter Your Name: ").strip()

if name.replace(" ","").isalpha()== False:
    print("Invalid Input:Only Letters are allowed:")
    exit()


new_list = name.split()

lenght = len(new_list)

if lenght != 2:
    print("First and Last Name Are Mandatory:")
    exit()

print(new_list[0][0].upper()+"."+new_list[1][0].upper())

   






