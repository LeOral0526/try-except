status = False
while(not status):
    try:
        age = int(input("Enter age: "))
        if 0 <= age <= 120:
            if age >= 18:
                print("Adult")
                status = True
            else:
                print("Minor")
                status = True

        else:
            print("Error age must be 0-120")
    except ValueError:
        print("Error: Please enter a number")
