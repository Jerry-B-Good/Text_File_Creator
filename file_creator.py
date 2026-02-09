name = input("What's your name? \n")
color = input("What's your favorite color? \n")
with open('D:\\Users\\Derrick Auguar\\Documents\\Projects\\Text_File_Creator\\example.txt', mode='w') as file:
    file.write(f"{name} created this file")
    file.write(f"\n{name}'s favorite color is {color}")