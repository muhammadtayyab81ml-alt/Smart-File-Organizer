# Smart File Organizer 📁

A Python-based file organization tool that automatically sorts files into different categories based on their extensions. It helps users keep their folders clean and organized.

## 🚀 Features

- Select a folder from your computer.
- Scan files inside the selected folder.
- View detailed file information.
- Display a list of filenames.
- Search for specific files.
- Automatically categorize files by extension.
- Create category folders automatically.
- Preview file organization before moving files.
- Ask for user confirmation before organizing.
- Prevent overwriting existing files.
- Generate an organization summary.

## 📂 File Categories

| Category | Supported Extensions |
|---|---|
| Pictures | .jpg, .jpeg, .png, .gif, .webp |
| Documents | .docx, .doc, .txt, .xlsx, .pptx |
| Videos | .mp4, .mkv, .avi, .mov |
| Audio | .mp3, .wav, .aac |
| Archives | .zip, .rar, .7z |
| Others | All remaining file types |

## 🛠️ Technologies Used

- Python
- Object-Oriented Programming (OOP)
- OS Module
- Shutil Module
- Exception Handling

## 📁 Project Structure

```text
Smart-File-Organizer/
│
├── main.py
├── file_manager.py
├── file_organizer.py
├── README.md
│
└── Screenshots/
    ├── after-organization.png
    ├── before-organization.png
    ├── main-menu.png
    └── preview.png
```

## ⚙️ How to Run

1. Download or clone this repository.
2. Open the project folder in your terminal.
3. Run the following command:

```bash
python main.py
```

4. Select a folder.
5. Scan the files.
6. Preview the organization.
7. Confirm with YES to organize the files.

## 📸 Screenshots

### 1. Main Menu

![Main Menu](Screenshots/main-menu.png)

### 2. Before Organization

![Before Organization](Screenshots/before-organization.png)

### 3. Organization Preview

![Preview](Screenshots/preview.png)

### 4. After Organization

![After Organization](Screenshots/after-organization.png)

## ⚠️ Important Note

- Existing files with the same destination filename are skipped to prevent overwriting.
- The program moves actual files. Always test it using a separate folder containing copied files.

## 🎯 Learning Objectives

This project helped me practice:

- Classes and Objects
- Constructors and Methods
- Dictionaries and Loops
- Conditional Statements
- Modules and Imports
- File and Folder Management
- Exception Handling
- Python Automation

## 👨‍💻 Author

Created as part of my Python learning journey.
