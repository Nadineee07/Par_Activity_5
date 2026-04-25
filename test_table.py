# Create and Write to a File
from pathlib import Path

student_id = "2025-3615"
student_name = "Nadine Aira C. Par"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"
file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")

print(f"File created and text written at: {file_path}")

# Read File Content
from pathlib import Path

# Use the same ID you used in Step 1
student_id = "2025-3615" 

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"intro_{student_id}.txt"

# This command reads the whole file as one string
content = file_path.read_text()
print(content)

# Append to a File
from pathlib import Path

# Keep your ID consistent
student_id = "2025-3615" 

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

# Open with "a" for Append mode
with file_path.open("a") as f:
    f.write("\nThis is a new line.")

print(f"Line appended to: {file_path}")

# Try if append is working by running the code 2 again
# Read File Content
from pathlib import Path

# Use the same ID you used in Step 1
student_id = "2025-3615" 

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"intro_{student_id}.txt"

# This command reads the whole file as one string
content = file_path.read_text()
print(content)

# Write Multiple Lines
from pathlib import Path

student_id = "2025-3615" 

documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"lines_{student_id}.txt"

# A list of strings to be written
lines = ["Line 1", "Line 2", "Line 3"]

with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {file_path}")

# Read File Line by Line
from pathlib import Path

student_id = "2025-3615" 

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

with file_path.open("r") as f:
    for line in f:
        print(line.strip())

        # Count Words in File
from pathlib import Path

student_id = "2025-3615" 
student_name = "Nadine Aira C. Par" 

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

# Read the full text
text = file_path.read_text()
# Split the text into a list of words and count them
word_count = len(text.split())

print(f"{student_name} (ID: {student_id}) - Word count in file '{file_path.name}': {word_count}")

# Copy File
import shutil
from pathlib import Path

student_id = "2025-3615" # Your ID

documents_path = Path.home() / "Documents" / "Activity_5_Files"
src = documents_path / f"intro_{student_id}.txt"
dst = documents_path / f"intro_copy_{student_id}.txt"

# Copy the file
shutil.copy(src, dst)

print(f"File copied successfully from {src.name} to {dst.name}.")

from pathlib import Path
import shutil

# --- 1. DEFINITIONS (Prevents NameError) ---
student_id = "2025-3615" # Use your actual ID
base_path = Path.home() / "Documents" / "Activity_5_Files"
base_path.mkdir(parents=True, exist_ok=True)

# Define the paths
original_file = base_path / f"intro_{student_id}.txt"
copy_file = base_path / f"intro_copy_{student_id}.txt"
renamed_file = base_path / f"intro_renamed_{student_id}.txt"

# --- 2. PREPARATION ---
# We create a fresh file to make sure No. 8 has something to rename
original_file.write_text("This is the original text.")
shutil.copy(original_file, copy_file)

print("--- RESULTS FOR TABLE ---")

# --- 3. NO. 8 RENAME ---
if renamed_file.exists():
    renamed_file.unlink() # Delete old one so rename doesn't crash

copy_file.rename(renamed_file)
print(f"Actual Output: File renamed successfully to {renamed_file.name}")

# --- 4. NO. 9 DELETE ---
if renamed_file.exists():
    renamed_file.unlink()
    print(f"Actual Output: File deleted successfully from: {renamed_file.name}")

   # --- STEP 10: CREATE DIRECTORY ---
# We define the path for the new folder
json_dir = base_path / f"data_{student_id}"

# Create the directory
# parents=True: Creates any missing folders in the path
# exist_ok=True: Prevents an error if the folder already exists
json_dir.mkdir(parents=True, exist_ok=True)

print(f"Actual Output: Directory created at: {json_dir.name}")

import json

# --- STEP 11: WRITE JSON FILE ---
# 1. Prepare the data (A Python Dictionary)
student_info = {
    "name": "Nadine Aira C. Par",
    "id": student_id,
    "course": "Programming",
    "status": "Step 11 Complete"
}

# 2. Define the file path (putting the file INSIDE the data folder)
json_file_path = json_dir / f"student_{student_id}.json"

# 3. Write the data to the file
with json_file_path.open("w") as f:
    # json.dump converts the dictionary into JSON text and saves it
    json.dump(student_info, f, indent=4)

print(f"No. 11 Actual Output: JSON file created: {json_file_path.name}")

# --- READ JSON FILE ---
import json
from pathlib import Path

# Personal details
student_id = "2025-3615"

# 1. Open the file in read mode ('r')
with open(json_file_path, "r") as f:
    # 2. Use json.load to convert the file text back into a dictionary
    loaded_data = json.load(f)

# 3. Print the loaded data to see the output
print(f"Actual Output: {loaded_data}")

import csv

# --- WRITE CSV FILE ---
from pathlib import Path

# Personal details 
student_id = "2025-3615"
student_name = "Nadine Aira C. Par"

# 1. Prepare the column titles
header = ['Name', 'Student ID', 'Score']

# 2. Prepare the 4 data rows (names, IDs, and scores)
rows = [
    ['Nadine Aira Par', '2025-3615', '94'],
    ['Maria Ana', '2025-5678', '90'],
    ['Ben Cruz', '2025-1002', '85'],
    ['Michael Lopez', '2026-3456', '95']
]

# 3. Define the file path
csv_path = base_path / f"student_records_{student_id}.csv"

# 4. Write the data to the CSV
with open(csv_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)   # Writes the header row
    writer.writerows(rows)    # Writes all 4 name rows at once

print(f"Actual Output: CSV file created with 4 records.")

# --- STEP 14: READ CSV FILE ---
import csv
from pathlib import Path

print("Actual Output:")

# 1. Open the CSV file we just created in read mode ('r')
with open(csv_path, 'r') as f:
    # 2. Initialize the csv reader
    reader = csv.reader(f)
    
    # 3. Use a for loop to print every row in the file
    for row in reader:
        print(row)

        # --- FILE NOT FOUND HANDLING ---
from pathlib import Path

# Personal details
student_id = "2025-3615" # Keep using your actual ID

# Define a path to a file that does NOT exist
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"missing_file_{student_id}.txt"

# Attempt to read the file and handle error
try:
    print(file_path.read_text())
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")

    # --- STEP 16: COUNT .txt FILES ---
from pathlib import Path

# Personal details
student_id = "2025-3615"  # Update with your ID

# Define directory path
documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Find all .txt files in the directory using glob
txt_files = list(documents_path.glob("*.txt"))

# Display count and file names
print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path.name}")
for file in txt_files:
    print(file.name)

    # --- FILE METADATA ---
import os
import time
from pathlib import Path

# Use the ID that matches your file name
student_id = "2025-3615" 

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

# Retrieve and display file metadata
if file_path.exists():
    stat = file_path.stat()
    print(f"No. 17 Actual Output:")
    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    # This matches the 'else' block in your manual photo
    print(f"File {file_path.name} not found for Student ID: {student_id}")

    # --- UPPERCASE AND NUMBER LINES ---
from pathlib import Path

# Use the ID you want to process
student_id = "2025-3615" 

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before reading (This creates it if it's missing)
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

# 1. Read the lines and split them into a list
lines = file_path.read_text().splitlines()

# 2. Open file in "w" (write) mode to overwrite with new format
with file_path.open("w") as f:
    # enumerate(lines, 1) starts the counter at 1 instead of 0
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Actual Output: Lines formatted and updated in file: {file_path.name}")

# --- STEP 19: REVERSE FILE CONTENT ---
from pathlib import Path

# Use the same ID as step 18
student_id = "2025-3615"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before processing
if file_path.exists():
    # 1. Read the lines and split into a list
    lines = file_path.read_text().splitlines()
    
    # 2. Reverse the list order
    lines.reverse()
    
    # 3. Overwrite the file with the reversed lines
    with file_path.open("w") as f:
        f.write("\n".join(lines))
    
    print(f"No. 19 Actual Output: File lines reversed for Student ID: {student_id}")
else:
    print("File not found.")
# --- STEP 20: MERGE TWO FILES ---
from pathlib import Path

# Personal details
student_id = "2025-3615"

# Define file paths
documents_path = Path.home() / "Documents" / "Activity_5_Files"
f1 = documents_path / f"intro_{student_id}.txt"
f2 = documents_path / f"lines_{student_id}.txt"
merged = documents_path / f"merged_{student_id}.txt"

# Ensure both source files exist (Safety Check)
if not f1.exists():
    f1.write_text(f"Welcome {student_id} to File Handling!")
if not f2.exists():
    f2.write_text("3: LINE 3\n2: LINE 2\n1: LINE 1")

# Merge contents of both files into 'merged'
with merged.open("w") as mf:
    mf.write(f1.read_text()) # Write first file content
    mf.write("\n")           # Add a line break in between
    mf.write(f2.read_text()) # Write second file content

print(f"No. 20 Actual Output: Files merged successfully for Student ID: {student_id}")
