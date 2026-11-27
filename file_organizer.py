import os
import shutil

# Map extensions to folder names
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java"],
}

def organize(folder):
    if not os.path.exists(folder):
        print("Folder does not exist!")
        return

    count = 0
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if not os.path.isfile(filepath):
            continue

        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for category, extensions in CATEGORIES.items():
            if ext in extensions:
                dest_folder = os.path.join(folder, category)
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(filepath, os.path.join(dest_folder, filename))
                print(f"Moved {filename} -> {category}/")
                count += 1
                moved = True
                break

        if not moved:
            dest_folder = os.path.join(folder, "Others")
            os.makedirs(dest_folder, exist_ok=True)
            shutil.move(filepath, os.path.join(dest_folder, filename))
            print(f"Moved {filename} -> Others/")
            count += 1

    print(f"\nDone! Organized {count} files.")

if __name__ == "__main__":
    folder = input("Enter folder path to organize: ").strip()
    # Example: C:/Users/Shivani/Downloads  or  /Users/shivani/Downloads
    organize(folder)