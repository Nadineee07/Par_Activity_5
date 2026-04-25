import os
from pathlib import Path

# 1. SETUP - Point to your existing activity folder
student_id = "2025-3615"  # Replace with your actual ID
data_folder = Path.home() / "Documents" / "Activity_5_Files"

# 2. INPUT - Automatically load all .txt files in the folder
txt_files = list(data_folder.glob("*.txt"))

print(f"--- CONTENT COMPLEXITY ANALYSIS for {student_id} ---")
print(f"{'Filename':<25} | {'Lines':<6} | {'Words':<6} | {'Chars':<6} | {'W/Line':<6}")
print("-" * 65)

# 3. CALCULATIONS
for f_path in txt_files:
    # Read text and ignore empty lines at the end
    content = f_path.read_text().strip()
    
    if not content:
        continue

    lines = content.splitlines()
    words = content.split()
    
    num_lines = len(lines)
    num_words = len(words)
    num_chars = len(content)
    
    # Compute metrics (Words per line)
    wpl = round(num_words / num_lines, 2) if num_lines > 0 else 0
    
    # 4. OUTPUT - Display in tabular format
    print(f"{f_path.name:<25} | {num_lines:<6} | {num_words:<6} | {num_chars:<6} | {wpl:<6}")

print("-" * 65)
print("Analysis Complete.")

import os
from pathlib import Path

# 1. SETUP - Let's be very specific about the path
# This looks exactly in your user Documents folder
data_folder = Path.home() / "Documents" / "Activity_5_Files"

print(f"DEBUG: Looking for files in: {data_folder}")

# 2. CHECK IF FOLDER EXISTS
if not data_folder.exists():
    print("ERROR: The folder 'Activity_5_Files' does not exist in Documents!")
else:
    # 3. FIND ALL TEXT FILES
    txt_files = list(data_folder.glob("*.txt"))
    
    if len(txt_files) == 0:
        print("ERROR: No .txt files found. Did you run steps 1-20 first?")
    else:
        print(f"\n--- CONTENT COMPLEXITY ANALYSIS ---")
        print(f"{'Filename':<25} | {'Lines':<6} | {'Words':<6} | {'Chars':<6}")
        print("-" * 55)

        for f_path in txt_files:
            content = f_path.read_text().strip()
            
            # Simple calculations
            lines = len(content.splitlines())
            words = len(content.split())
            chars = len(content)
            
            print(f"{f_path.name:<25} | {lines:<6} | {words:<6} | {chars:<6}")
        
        print("-" * 55)
        print("Analysis Complete.")

        # --- UPDATED EXERCISE 1: WITH ALL COLUMNS ---
print(f"\n--- CONTENT COMPLEXITY ANALYSIS ---")
# Adjusting headers to fit the new columns
print(f"{'Filename':<22} | {'Lines':<4} | {'Words':<4} | {'Chars':<5} | {'W/L':<5} | {'C/W':<5}")
print("-" * 65)

for f_path in txt_files:
    content = f_path.read_text().strip()
    
    # 1. Basic Counts
    lines = len(content.splitlines())
    words = len(content.split())
    chars = len(content)
    
    # 2. Math for the extra columns
    # Words per Line (Total Words / Total Lines)
    wpl = round(words / lines, 2) if lines > 0 else 0
    
    # Characters per Word (Total Characters / Total Words)
    cpw = round(chars / words, 2) if words > 0 else 0
    
    # 3. Output with the new math
    print(f"{f_path.name:<22} | {lines:<4} | {words:<4} | {chars:<5} | {wpl:<5} | {cpw:<5}")

print("-" * 65)

import string
from collections import Counter

print("\n--- EXERCISE 2: WORD FREQUENCY ANALYZER ---")

# 1. SETUP - Use a list of "stopwords" to ignore
stopwords = ["the", "is", "and", "to", "in", "a", "of", "it", "this", "with"]
all_text = ""

# 2. INPUT - Combine text from all .txt files
for f_path in txt_files:
    all_text += f_path.read_text().lower() + " "

# 3. CALCULATIONS - Normalize text (remove punctuation)
clean_text = all_text.translate(str.maketrans('', '', string.punctuation))
words = clean_text.split()

# Filter out stopwords and short words
meaningful_words = [w for w in words if w not in stopwords and len(w) > 2]

# Count frequencies
word_counts = Counter(meaningful_words)
most_common = word_counts.most_common(5) # Get top 5

# 4. OUTPUT - Display results
print(f"{'Word':<15} | {'Frequency':<10}")
print("-" * 30)
for word, count in most_common:
    print(f"{word:<15} | {count:<10}")

# Export to CSV (Optional per manual instructions)
csv_path = data_folder / f"word_frequency_{student_id}.csv"
with open(csv_path, "w") as f:
    f.write("Word,Count\n")
    for word, count in word_counts.items():
        f.write(f"{word},{count}\n")

        # ... (rest of your Exercise 2 code above) ...

# Export to CSV (This part creates the file)
csv_path = data_folder / f"word_frequency_{student_id}.csv"
with open(csv_path, "w") as f:
    f.write("Word,Count\n")
    for word, count in word_counts.items():
        f.write(f"{word},{count}\n")

# ADD THIS LINE:
print(f"\nFull word frequency data exported to: {csv_path.name}")

# --- ADDITIONAL EXERCISE 3: SMART BACKUP SYSTEM ---
from datetime import datetime
import os

print("\n--- EXERCISE 3: SMART BACKUP SYSTEM ---")

# 1. SETUP - Make sure these match your real info
student_id = "2025-3615" 
student_name = "Nadine Aira C. Par"
data_folder = Path.home() / "Documents" / "Activity_5_Files"

# 2. SOURCE & DESTINATION
source_file = data_folder / f"merged_{student_id}.txt"
backup_dir = data_folder / f"backup_{student_id}"
backup_dir.mkdir(exist_ok=True)

if source_file.exists():
    # 3. GENERATE METADATA
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"{source_file.stem}_{student_id}_{timestamp}.txt"
    dest_path = backup_dir / backup_filename
    file_size = os.path.getsize(source_file) # Gets size in bytes
    
    # 4. PERFORM BACKUP
    dest_path.write_text(source_file.read_text())
    
    # 5. UPDATE LOG (Matches all 5 manual requirements)
    log_file = data_folder / f"backup_log_{student_id}.txt"
    with log_file.open("a") as log:
        log.write(f"ID & Name: {student_id} - {student_name}\n")
        log.write(f"Original: {source_file.name}\n")
        log.write(f"Timestamp: {timestamp}\n")
        log.write(f"Size: {file_size} bytes\n")
        log.write(f"Path: {dest_path}\n")
        log.write("-" * 50 + "\n")
    
    # 6. PRINT CONFIRMATION (Matches the example in the manual)
    print(f"Backup completed for {student_id} ({student_name})")
    print(f"File saved as: {backup_filename}")
    print(f"Log updated at: {data_folder}/backup_{student_id}/")
else:
    print("Error: Merged file not found. Check Step 20!")

import os, string
from pathlib import Path
from datetime import datetime
from collections import Counter

# 1. Setup
id = "2025-3615"
name = "Nadine Aira C. Par"
folder = Path.home() / "Documents" / "Activity_5_Files"
files = list(folder.glob("*.txt"))

# 2. Combined Logic for Analysis (Ex 1 & 2)
all_text = ""
print(f"{'Filename':<20} | {'L':<3} | {'W':<3} | {'C':<3} | {'W/L':<4} | {'C/W':<4}")
for f in files:
    txt = f.read_text().strip()
    all_text += txt.lower() + " "
    l, w, c = len(txt.splitlines()), len(txt.split()), len(txt)
    wpl, cpw = round(w/l, 2), round(c/w, 2)
    print(f"{f.name:<20} | {l:<3} | {w:<3} | {c:<3} | {wpl:<4} | {cpw:<4}")

# 3. Word Frequency (Ex 2)
clean = all_text.translate(str.maketrans('', '', string.punctuation))
top_5 = Counter([w for w in clean.split() if len(w) > 3]).most_common(5)

# 4. Smart Backup (Ex 3)
src = folder / f"merged_{id}.txt"
ts = datetime.now().strftime("%Y%m%d_%H%M%S")
bkp_path = folder / f"backup_{id}" / f"merged_{id}_{ts}.txt"
bkp_path.parent.mkdir(exist_ok=True)
bkp_path.write_text(src.read_text())

print(f"\nMost Common: {top_5}")
print(f"Backup Successful: {bkp_path.name}")