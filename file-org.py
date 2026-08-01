import os
import shutil
from pathlib import Path

# Get folder path from user
folder_path = input("Enter the folder path to organize: ").strip()

# Check if folder exists
if not os.path.exists(folder_path):
    print("Error: Folder does not exist.")
    exit()

# File categories
file_categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Code": [".py", ".java", ".cpp", ".html", ".css", ".js"]
}

# Get all files
files = os.listdir(folder_path)

# Organize files
for file in files:

    file_path = os.path.join(folder_path, file)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    # Get file extension
    extension = Path(file).suffix.lower()

    # Check which category the file belongs to
    moved = False

    for category, extensions in file_categories.items():

        if extension in extensions:

            # Create category folder
            destination_folder = os.path.join(
                folder_path,
                category
            )

            os.makedirs(
                destination_folder,
                exist_ok=True
            )

            # Move file
            shutil.move(
                file_path,
                destination_folder
            )

            print(f"Moved: {file} -> {category}")

            moved = True
            break

    # Move unknown files to Others
    if not moved:

        other_folder = os.path.join(
            folder_path,
            "Others"
        )

        os.makedirs(
            other_folder,
            exist_ok=True
        )

        shutil.move(
            file_path,
            other_folder
        )

        print(f"Moved: {file} -> Others")


print("\nFile organization completed successfully!")