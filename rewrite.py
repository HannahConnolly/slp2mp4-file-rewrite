import os
from pprint import pprint

def exit_gracefully(message):
    print(message)
    input("\nPress Enter to continue...")
    exit(0)

def print_welcome_message():
    print("===================================")
    print("  SLP to MP4 File Rename Utility   ")
    print("===================================\n")

def get_corrected_prefix(tokens):
    prefix_builder = ""
    prefix_list = []
    print("\nDetected tokens in the first filename:")
    for i, token in enumerate(tokens):
        if i < 5:
            prefix_builder += token + " "
            print(f"{i + 1}: '{prefix_builder.strip()}'")
            prefix_list.append(prefix_builder.strip())
    choice = input("\nEnter the number of the correct prefix token, or '0' to exit: ")
    if choice == '0':
        exit_gracefully("Operation cancelled by user.")
    try:
        choice_index = int(choice) - 1
        if 0 <= choice_index < len(tokens) and choice_index < 5:
            return prefix_list[choice_index]
        else:
            exit_gracefully("Invalid choice. Exiting.")
    except ValueError:
        exit_gracefully("Invalid input. Exiting.")

print_welcome_message()

tournament_name = input("Enter tournament name: ")

file_list = os.listdir()
set_list = [file for file in file_list if file.endswith(".mp4")]

if len(set_list) == 0:
    exit_gracefully("No .mp4 files found in the current directory.")

print("\nDetected .mp4 files:")
pprint(set_list)

# split string by space and take the second part
set_list_prefix = set_list[0].split(" ")[0]
confirmation = input("\nPrefix autodetected \"" +set_list_prefix+ "\", is this correct?: ").lower()
if confirmation != 'y':
    set_list_prefix = get_corrected_prefix(set_list[0].split(" "))
set_list_prefix_len = len(set_list_prefix)

# final check to ensure prefix length is valid, and tournament name is written correctly
if set_list_prefix_len == 0:
    exit_gracefully("Error: The prefix length is zero. Please ensure the filenames are formatted correctly.")

print("Example new filename: ")
print(tournament_name + " " + set_list[0][set_list_prefix_len + 1:])
confirmation = input("\nIs this correct? (y/n): ").lower()
if confirmation != 'y':
    exit_gracefully("Operation cancelled by user.")

# delete folder name before the set
for set in set_list:
    source = set
    destination = tournament_name + " " + set[set_list_prefix_len + 1:]
    print("Source: ", source)
    print("Destination: ", destination)
    os.rename(source, destination)

print("Renaming completed!")
