

while True:
    print("===== MAIN MENU =====")
    choice = input("\n1 - Add a film\n2 - Update a film\n3 - Delete a film entry\n")

    if choice == "1":
        name = input("Enter the name of the movie: ")

    elif choice == "2":
        id = input("Enter the ID of the movie you want to update: ")
        name = input("Enter a new name for the movie: ")

    elif choice == "3":
        id = input("Enter the ID of the movie you want to delete: ")

    else:
        break

print("TESTING outside of loop")






