from pathlib import Path

# Step 2: Define your custom folder (Using your Surname as requested)
# Replace 'YourSurname' with your actual last name
output_dir = Path.home() / "Documents" / "Par_Activity_5"
output_dir.mkdir(exist_ok=True) 

# Step 3: Define the file path inside that folder
file_path = output_dir / "Act5_example.txt"

# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.\n")
    # TRY IT: Adding the third line
    file.write("Python makes file handling easy!\n")

# Step 5: Confirm the file is saved
print(f"File successfully saved to: {file_path.resolve()}")

# --- Reading from a File ---

# Step 1: Read the entire file content if it exists
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("--- Full File Content ---")
        print(content)

# Step 2: Read line-by-line with the "Try It" modifications
print("\n--- Filtered Lines (Contain 'Python') ---")
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        clean_line = line.strip()
        
        # TRY IT 1: Only print lines containing the word "Python"
        if "Python" in clean_line:
            print(f"Line {line_number}: {clean_line}")
            
        # TRY IT 2: Experiment with .split() to count words in each line
        words = clean_line.split()
        print(f"   (Word count for this line: {len(words)})")

        # --- Appending Data ---

# Step 1: Open file in append mode
# We use "a" to keep existing text
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")
    
    # TRY IT 1: Append multiple lines using a list and .writelines()
    extra_lines = [
        "\nThis is line 5 from a list.",
        "\nThis is line 6 from a list."
    ]
    file.writelines(extra_lines)

    # TRY IT 2: Ask the user for input and append that to the file
    user_text = input("\nEnter something to add to the file: ")
    file.write(f"\nUser added: {user_text}")

print("Data appended successfully.")

from datetime import datetime
import shutil

# Step 2: Define working directory (using the one we made earlier)
backup_dir = output_dir 

# Step 3: Define the function to write with an automatic backup
def write_with_backup(filename, content):
    file_path = backup_dir / filename
    
    # Check if the file exists before we overwrite it
    if file_path.exists():
        # Create a timestamp (YearMonthDay_HourMinuteSecond)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # TRY IT: Add your surname to the backup filename format
        # Example: Act5_example_Surname_backup_20260409_150001.txt
        backup_path = file_path.with_name(f"{file_path.stem}_Par_backup_{timestamp}{file_path.suffix}")
        
        # Copy the old file to the backup path
        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")
    
    # Now, write the new content to the original file
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
        print(f"File updated: {file_path.name}")

# Step 5: Run the demonstration
print("\n=== File Backup Demo ===")
# This creates the file for the first time
write_with_backup("demo.txt", "This is the initial content.")

# This triggers the backup because 'demo.txt' now exists
write_with_backup("demo.txt", "This is the updated content.")

import shutil
from datetime import datetime
from pathlib import Path

# Setup Directory (Using your Surname as requested in 'Try It')
backup_dir = Path.home() / "Documents" / "Par_Activity_5"
backup_dir.mkdir(exist_ok=True)

def file_manager():
    print("--- Welcome to the File Manager ---")
    file_name = input("Enter filename to work with (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file (Overwrite)")
        print("2. Append to file (Add to end)")
        print("3. Read file")
        print("4. Backup file")
        print("5. Exit")
        print("6. List all backup files (Try It Task)") # New option

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended successfully.")

        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\n--- File Content ---")
                    print(f.read())
            else:
                print("Error: File not found.")

        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                # TRY IT: Include Surname in backup name
                backup_file = file_path.with_name(f"{file_path.stem}_Par_backup_{timestamp}{file_path.suffix}")
                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. Original file does not exist.")

        elif choice == "5":
            print("Exiting the file manager. Goodbye!")
            break

        elif choice == "6": # TRY IT: Logic for listing all backups
            print("\n--- List of Existing Backups ---")
            # Use .glob to find all files with 'backup' in the name
            backups = list(backup_dir.glob("*_backup_*"))
            if backups:
                for b in backups:
                    print(f"Found: {b.name}")
            else:
                print("No backup files exist yet.")

        else:
            print("Invalid choice. Please choose 1-6.")

if __name__ == "__main__":
    file_manager()