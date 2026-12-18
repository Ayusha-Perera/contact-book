def menu ():
    print(
        " 1: Create \n 2: Read \n 3: Update \n 4: Delete"
    )

    input1 = input("type number here:")
    try:

        input_1= int(input1)
        if input_1 == 1:
            create()
        elif input_1==2:
            read()
        elif input_1==3:
            update()
        elif input_1==4:
            delete()
        else:
            print("Error")

    except:
        print("Invalid value")
        menu()
              


def create():
    print("Create")
    print("Create")

def read():
    print("Read")

def update():
    print("Update")

def delete():

    print("Delete")

menu()