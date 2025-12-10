with open("practice.txt",'w') as file:
    file.write("My name is Muhammed Ali\n i am practicing file management")

with open("practice.txt",'r') as file:
    info = file.read()
    print(info)
    