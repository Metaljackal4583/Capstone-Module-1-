"""
Capstone Project 1
Hotel room orders through OTA
Susilo Adi Wibowo

"""


def displayMenu(choice: int = 0):
    """
    Function to display the menus of the program based on inputted choice.

    :param choice: choice of the menu
    :return:
    """
    if choice == 0: # Main Menu
        print("Menu options:"
              "\n1. Read Entry"
              "\n2. Create Entry"
              "\n3. Update Entry"
              "\n4. Delete Entry"
              "\n5. Exit")

    elif choice == 1: # Read Menu
        print("Display Menu:"
              "\n1. Display All Entries"
              "\n2. Display Specific Entry"
              "\n3. Back")

    elif choice == 2: # Create Menu
        print("Create Menu:"
              "\n1. Insert an Entry"
              "\n2. Back")

    elif choice == 3:
        print("Update Menu:"
              "\n1. Update Entry"
              "\n2. Back")

    elif choice == 4:
        print("Delete Menu:"
              "\n1. Delete Entry"
              "\n2. Back")


def readMenu():
    """
    A function that handles the Read part of the program.

    """
    while True:
        displayMenu(1)
        createChoice = int(input("Enter choice: "))
        print() # Newline
        if createChoice == 1:
            if len(database) > 0:
                displayAllEntries()
            else:
                print("Data does not exist.\n")
        elif createChoice == 2:
            if len(database) > 0:
                keyChoice = input("Please enter the customer name: ")
                if not displayEntry(database, keyChoice):
                    print("Customer name does not exist.")
            else:
                print("Data does not exist.\n")

        elif createChoice == 3:
            break


def createMenu():
    """
    A function that handles the Create part of the program.
    :return: None
    """
    global database

    while True:
        displayMenu(2)
        createChoice = int(input("Enter choice: "))
        print() # Newline
        if createChoice == 1:
            customerName = str(input("Please enter the customer name: "))
            if customerName.strip().lower() in (i.lower() for i in database):
                print("Data already exists.")
            else:
                customerData = getCustomerDataFromInput()
                tempList = {customerName: customerData}
                displayEntry(tempList, customerName)
                if getConfirmation("Save entry to main database (y/n): "):
                    database[customerName.lower()] = customerData

        elif createChoice == 2:
            break

        else:
            print("Invalid choice try again.")


def updateMenu():
    """
    A function that handles the update part of the program.
    :return: None
    """
    global database

    while True:
        tempDict = {}
        displayMenu(3)
        menuChoice = int(input("Enter choice: "))
        print() # Newline
        if menuChoice == 1:
            customerChoice = input("Please enter the customer name: ")
            if customerChoice.strip().lower() in (i.lower() for i in database):
                tempDict[customerChoice] = database[customerChoice].copy()
                displayEntry(tempDict, customerChoice)
                if getConfirmation("Would you like to continue updating (y/n); "):
                    updateChoice = getUpdateChoice(database, customerChoice) # Gets the update field and data from user
                    tempDict[customerChoice][updateChoice[0].title()] = updateChoice[1]
                    print(tempDict)
                    displayEntry(tempDict, customerChoice)
                    if getConfirmation("Would you like to apply updates (y/n): "):
                        database[customerChoice][updateChoice[0].title()] = updateChoice[1]
                        print("Customer entry successfully updated.")

            else:
                print("The customer name that you entered does not exist.")

        elif menuChoice == 2:
            break

        else:
            print("Invalid choice try again.")


def deleteMenu():
    """
    A function that handles the Delete part of the program
    :return:
    """
    global database
    while True:
        displayMenu(4)
        menuChoice = int(input("Enter choice: "))
        print()  # Newline
        if menuChoice == 1:
            customerChoice = input("Please enter the customer name to delete: ")
            if customerChoice.strip().lower() in (i.lower() for i in database):
                displayEntry(database, customerChoice)
                if getConfirmation("Would you like to continue to delete the entry (y/n): "):
                    del database[customerChoice]
                    print("Customer entry successfully deleted.\n")

            else:
                print("The customer name that you entered does not exist.\n")

        elif menuChoice == 2:
            break

        else:
            print("Invalid choice try again.")


def getConfirmation(message = "Confirm choice (y/n): "):
    """
    Helper function that handles yes no confirmation.

    :param message: Input message
    :return:
    """
    while True:
        choice = input(message)
        if choice.lower() == "y":
            return True
        elif choice.lower() == "n":
            return False
        else:
            print("Invalid choice try again.")


def getCustomerDataFromInput():
    """
    Gets the entry data from csv formatted user input.
    Then forms it into a dictionary according to the template and returns it

    :return: inputted data as dict
    """
    dataCustomer = {"Reservation": "",
                    "Check In": "",
                    "Check Out": "",
                    "Room": "",
                    "Person": "",
                    "Ota": ""} # Initailize Dict with empty value as placeholder
    print("Enter customer data separated by commas, in the format of\n"
          "Reservation Date,Check in date,Check out date,Room,Person,OTA.\n"
          "Dates in the format of dd-mm-yyyy.")
    inputData = input("Enter customer data: ").split(",")
    if verifyValidDate(inputData[0]): # Reservation date check using function
        dataCustomer["Reservation"] = inputData[0]
    if verifyValidDate(inputData[1]): # Check in date check using function
        dataCustomer["Check In"] = inputData[1]
    if verifyValidDate(inputData[2]): # Check out date check using function
        dataCustomer["Check Out"] = inputData[2]
    if inputData[3].isnumeric(): # Checks if Room part is all numbers
        dataCustomer["Room"] = inputData[3]
    if inputData[4].isnumeric(): # Checks if Person part is all numbers
        dataCustomer["Person"] = inputData[4]
    dataCustomer["Ota"] = inputData[5] # Puts OTA String into Dict
    return dataCustomer


def displayTableHeader():
    """
    Displays the header for the table.
    """
    print(f"{"Index":<5}| "  
          f"{"Name":<20}| "
          f"{"Reservation":<12}| "
          f"{"Check in":<11}| "
          f"{"Check out":<11}| "
          f"{"Room":<5}| "
          f"{"Person":<7}| "
          f"{"OTA":<15}")


def printEntry(database, key, index = 1):
    """
    Prints a specific entry of the table
    This function is designed to only be called from inside function and code
    where databse and key is already verified to exist.
    :param database: Database of Data.
    :param key: Primary key.
    :param index: Number to fill index column.
    """
    print(f"{index:<5}| "
          f"{key.title():<20}| "
          f"{database[key]['Reservation']:<12}| "
          f"{database[key]['Check In']:<11}| "
          f"{database[key]['Check Out']:<11}| "
          f"{database[key]['Room']:<5}| "
          f"{database[key]['Person']:<7}| "
          f"{database[key]['Ota']:<15}")


def displayEntry(database, key):
    """
    Checks if key is in database and displays it.
    :param database: Database of Data.
    :param key: Primary Key.
    """
    if key.strip().lower() in (i.lower() for i in database):
        displayTableHeader()
        printEntry(database, key)
        return True
    else:
        return False


def displayAllEntries():
    """
    Displays all the entries from the inputted database in table form.
    :param database: input database
    """
    index = 0
    displayTableHeader()

    for name, details in database.items():
        index += 1
        printEntry(database, name, index)
    print() # Newline


def getUpdateChoice(dictBase, key):
    """
    Gets the field that the user wants to update, then checks said input if it
    is a valid column/choice.
    :param dictBase: Database of Entry.
    :param key: Primary Key.
    :return: list containing column key and updated value, or cancel.
    """
    choices = [i[0] for i in database[key].items()]
    updateData = []
    while True:
        print(choices)
        updateChoice = input("Which field would you like to update? or cancel to back out: ")
        if any(updateChoice.lower() == i.lower() for i in choices):
            updateData.append(updateChoice)
            entryDataNew = input("Enter replacement data: ")
            updateData.append(entryDataNew)
            return updateData
        elif updateChoice.lower() == "cancel":
            return "cancel"
        else:
            print("Invalid choice.")


def verifyValidDate(inputString):
    """
    validates whether an inputted date is in the correct format of that of a date.
    :param inputString: inputted date.
    :return: bool True or False.
    """
    listString = list(inputString)
    if len(listString) == 10 and listString[2] == "-" and listString[5] == "-":
        del listString[2:6:3]
        if all(x.isnumeric() for x in listString):
            return True
    return False



database = {}

while True:
    displayMenu(0)
    userChoice = int(input("Enter a number for the menu: "))
    if userChoice == 1:
        readMenu()
    elif userChoice == 2:
        createMenu()
    elif userChoice == 3:
        updateMenu()
    elif userChoice == 4:
        deleteMenu()
    elif userChoice == 5:
        break
    else:
        print("Invalid choice.")


