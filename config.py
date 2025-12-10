try:
    with open("config.txt") as file:
        name =file.read()
        print(f"Welcome,{name}")
except Exception:
    with open("config.txt",'w') as file:
        file.write("plkdlfsjpa")




    

