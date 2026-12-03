# this is a smart organizer created with the use of ai for the purpose of learning and building my portfolio
# import my moddules that i am going to be using to code
# i have to look for a way to define what a file category will contain and look like
# i then have to write a function that will identify the file extensions and group them into their respective categories
# i have to create a folder or a new directory that will contain each of the file categories that will be grouped
# i also have to consider that i don't want to overwrite any files that already exist in the destination folder, so I will write a condition to check for that
# after then i write the program that starts the whole code and helps runs it

from pathlib import Path
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QFileDialog

# The essense of putting this variable in all caps is to indicate that it is a constant and should not be changed
FILE_CAT = {
    "Photos": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".heic"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json", ".rs"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}

def get_category(file_path):
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CAT.items():
        if extension in extensions:
            return category

    return "Others"

def create_category_folder(base_folder, category):
    folder = base_folder / category
    folder.mkdir(exist_ok=True)
    return folder

# test_folder = Path.home() / "organizer_test"
# test_folder.mkdir(exist_ok=True)

# print(create_category_folder(test_folder, "Photos"))
# print(create_category_folder(test_folder, "Photos"))  # second run should not crash

def get_unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_path = destination.with_name(
            f"{destination.stem} ({counter}){destination.suffix}"
        )
        if not new_path.exists():
            return new_path
        counter += 1
        
# folder = Path.home() / "organizer_test" / "Photos"
# folder.mkdir(parents=True, exist_ok=True)

# test_file = folder / "image.jpg"
# test_file.touch()                                  # creates an empty file
# print(get_unique_path(test_file))                  # image (1).jpg

# (folder / "image (1).jpg").touch()
# print(get_unique_path(test_file))                  # image (2).jpg

def organize_folder(base_folder):
    base_folder = Path(base_folder)

    files = [item for item in base_folder.iterdir() if item.is_file()]

    for file in files:
        category = get_category(file)
        category_folder = create_category_folder(base_folder, category)
        destination = get_unique_path(category_folder / file.name)
        shutil.move(str(file), str(destination))
        
# test_folder = Path.home() / "organizer_test"
# test_folder.mkdir(exist_ok=True)

# for name in ["a.jpg", "b.mp4", "c.mp3", "d.pdf", "e.py", "f.zip", "g.exe"]:
#     (test_folder / name).touch()

# organize_folder(test_folder)

def choose_folder():
    folder = QFileDialog.getExistingDirectory(None, "Select the folder to organize")

    if folder:
        return Path(folder)
    return None

if __name__ == "__main__":
    app = QApplication(sys.argv)

    folder = choose_folder()

    if folder:
        organize_folder(folder)
        print("Done! Your files have been organized.")
    else:
        print("No folder selected.")