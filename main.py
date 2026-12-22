from file_manager import FileManager
from file_organizer import FileOrganizer

manager = FileManager()
organizer = FileOrganizer(manager)

def show_menu():
    print("\n========================================")
    print("         SMART FILE ORGANIZER        ")
    print("========================================")
    print("1. Select Folder")
    print("2. Scan Files")
    print("3. Show Files")
    print("4. Display Files")
    print("5. Search Files")
    print("6. Organize Files")
    print("7. View Categories")
    print("8. View Organization Summary")
    print("9. Exit")
    print("========================================")

while True:
    show_menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        manager.select_folder()

    elif choice == "2":
        manager.scan_files()

    elif choice == "3":
        manager.show_files()

    elif choice == "4":
        manager.display_files()

    elif choice == "5":
        manager.search_file()

    elif choice == "6":
        organizer.organize_files()

    elif choice == "7":
        organizer.view_categories()

    elif choice == "8":
        organizer.view_summary()
        
    elif choice == "9":
        print("Thank you for using this project!")
        break
    else:
        print("Ghalat choice! 1 se 9 tak number likhein.")