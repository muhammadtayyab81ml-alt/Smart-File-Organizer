import os
import shutil

class FileOrganizer:
    def __init__(self, manager):
        self.manager = manager
        self.summary = {}
        self.categories = {
            "Pictures":  (".jpg", ".jpeg", ".png", ".gif", ".webp"),
            "Documents": (".docx", ".doc", ".txt", ".xlsx", ".pptx"),
            "Videos":    (".mp4", ".mkv", ".avi", ".mov"),
            "Audio":     (".mp3", ".wav", ".aac"),
            "Archives":  (".zip", ".rar", ".7z"),
            "Others": ()
        }


    def organize_files(self):
        self.summary = {}

        if not self.manager.check_folder():
            return
        
        if not self.manager.files_info:
            print("Koi file nahi mili.")
            return

        print("========== PREVIEW ==========")
        for file in self.manager.files_info:
            category_name = "Others"

            for name, extensions in self.categories.items():
                if file["extension"] in extensions:
                    category_name = name
                    break

            file["category"] = category_name
            print(f"{file['name']} → {category_name}")

        choice = input("Do you want to continue? YES/NO: ").strip().lower()
        if choice != "yes":
            print("Cancelled.")
            return
        
        for file in self.manager.files_info:
            category_name = file["category"]
            folder = os.path.join(self.manager.path, category_name)
            destination = os.path.join(folder, file["name"])

            if os.path.exists(destination):
                print(f"{file['name']} pehle se {category_name} mein hai.")
                continue

            try:
                os.makedirs(folder, exist_ok=True)
                shutil.move(file["path"], destination)
                self.summary[category_name] = self.summary.get(category_name, 0) + 1
            except OSError:
                print(f"{file['name']} move nahi ho saki.")

        print(f"{sum(self.summary.values())} files organize hui.")
        self.manager.scan_files()

    def view_categories(self):
        print("\n========== FILE CATEGORIES ==========")

        for category_name, extensions in self.categories.items():
            print(f"{category_name}: {', '.join(extensions)}")

    def view_summary(self):
        if not self.summary:
            print("Abhi koi summary nahi. Pehle Organize Files chalayein.")
            return

        print("\n===== ORGANIZATION SUMMARY =====")
        for category_name, count in self.summary.items():
            print(f"{category_name}: {count} files")
        print(f"Total: {sum(self.summary.values())} files")