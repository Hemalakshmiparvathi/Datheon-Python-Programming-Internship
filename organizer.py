import os
import shutil
from pathlib import Path

# Folder to organize
TARGET_FOLDER = Path("Test_Files")

# File extension categories
FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"]
}


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files():
    moved = 0
    skipped = 0
    errors = 0

    if not TARGET_FOLDER.exists():
        print("Folder not found:", TARGET_FOLDER)
        return

    print("\nStarting File Organizer...\n")

    for file in TARGET_FOLDER.iterdir():

        if not file.is_file():
            continue

        category = get_category(file.suffix)

        destination_folder = TARGET_FOLDER / category

        try:
            destination_folder.mkdir(exist_ok=True)

            destination = get_unique_path(
                destination_folder / file.name
            )

            shutil.move(str(file), str(destination))

            print(f"Moved: {file.name} -> {category}")
            moved += 1

        except (PermissionError, FileExistsError, OSError) as error:
            print(f"Error moving {file.name}: {error}")
            errors += 1

    print("\n----- ORGANIZER SUMMARY -----")
    print("Total files moved:", moved)
    print("Skipped:", skipped)
    print("Errors:", errors)
    print("Organization completed!")


if __name__ == "__main__":
    organize_files()