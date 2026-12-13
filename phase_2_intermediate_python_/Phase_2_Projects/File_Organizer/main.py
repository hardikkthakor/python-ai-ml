import os
import shutil

# Get the project folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Get the test_files folder path
TEST_FOLDER = os.path.join(BASE_DIR, "test_files")

# File extension and category mapping
file_types = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".mp3": "Audio",
    ".py": "Python_Files"
}


# Store the number of moved files
summary = {
    "Images": 0,
    "Documents": 0,
    "Audio": 0,
    "Python_Files": 0
}


# Identify the category of a file
def get_category(filename):

    name, extension = os.path.splitext(filename)

    category = file_types.get(extension.lower())

    return category


# Check whether the test folder exists
if not os.path.isdir(TEST_FOLDER):

    print("test_files folder does not exist!")

else:

    try:

        files = os.listdir(TEST_FOLDER)

        for filename in files:

            # Get the complete source path
            source_path = os.path.join(TEST_FOLDER, filename)

            # Skip folders
            if not os.path.isfile(source_path):
                continue

            # Identify file category
            category = get_category(filename)

            if category:

                # Create the destination folder
                destination_folder = os.path.join(TEST_FOLDER, category)

                os.makedirs(destination_folder, exist_ok=True)

                # Create the destination file path
                destination_path = os.path.join(destination_folder, filename)

                # Handle duplicate filenames
                if os.path.exists(destination_path):

                    name, extension = os.path.splitext(filename)

                    counter = 1

                    new_filename = name + "_" + str(counter) + extension

                    while os.path.exists(os.path.join(destination_folder, new_filename)):
                        counter += 1

                        new_filename = name + "_" + str(counter) + extension

                    destination_path = os.path.join(destination_folder, new_filename)

                # Move the file
                shutil.move(source_path, destination_path)

                # Update the category count
                summary[category] += 1

                print(f"Moved: {filename} -> {category}")

            else:

                print(f"{filename} -> Unsupported file type!")

        # Display organization summary
        print("\n========== ORGANIZATION SUMMARY ==========")

        total_files = 0

        for category, count in summary.items():

            print(f"{category}: {count} files")

            total_files += count

        print("------------------------------------------")
        print(f"Total files moved: {total_files}")

    except (PermissionError, OSError) as error:

        print(f"File operation error: {error}")