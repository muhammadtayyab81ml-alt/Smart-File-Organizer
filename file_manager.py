import os

class FileManager:
    def __init__(self):
        self.path = ""
        self.files_info = []

    def select_folder(self):
        while True:
            print("\n========== FILE MANAGER ==========")
            path = input("Folder ka path likhein: ").strip().strip('"')

            if os.path.isdir(path):
                print("Ye folder mojood hai.")
                self.path = path
                self.files_info = []
                return path
            elif os.path.isfile(path):
                print("Ye folder nahi, file hai.")
            else:
                print("Is path par kuch mojood nahi.")

    def check_folder(self):
        if not self.path:
            print("Please select a folder first!")
            return False
        return True

    def scan_files(self):
        if not self.check_folder():
            return

        self.files_info = []

        for item in os.scandir(self.path):
            if item.is_file():
                self.files_info.append({
                    "name": item.name,
                    "extension": os.path.splitext(item.name)[1].lower(),
                    "path": os.path.abspath(item.path),
                    "size": item.stat().st_size
                })
        print(f"Scan mukammal. {len(self.files_info)} files mili.")

    def show_files(self):
        if not self.check_folder():
            return

        if not self.files_info:
            print("Koi file nahi. Pehle Scan Files chalayein.")
            return

        for file in self.files_info:
            print("\n----------------------------------")
            print("Name     :", file["name"])
            print("Extension:", file["extension"])
            print("Path     :", file["path"])
            print("Size     :", file["size"], "bytes")

    def display_files(self):
        if not self.check_folder():
            return

        if not self.files_info:
            print("Koi file nahi. Pehle Scan Files chalayein.")
            return

        print("\n========== FILES KI LIST ==========")
        for number, file in enumerate(self.files_info, start=1):
            print(f"{number}. {file['name']}")

    def search_file(self):
        if not self.check_folder():
            return

        if not self.files_info:
            print("Koi file nahi. Pehle Scan Files chalayein.")
            return

        file_name = input("Enter your file: ").strip().strip('"')

        for file in self.files_info:
            if file["name"].lower() == file_name.lower():
                print(f"{file['name']} file mojood hai.")

                data_choice = input("Kya ap file ka data lena chahte hain [YES/NO]: ").strip().lower()
                if data_choice == "yes":
                    print("\n----------------------------------")
                    print("Name     :", file["name"])
                    print("Extension:", file["extension"])
                    print("Path     :", file["path"])
                    print("Size     :", file["size"], "bytes")
                return

        print(f"{file_name} file mojood nahi.")