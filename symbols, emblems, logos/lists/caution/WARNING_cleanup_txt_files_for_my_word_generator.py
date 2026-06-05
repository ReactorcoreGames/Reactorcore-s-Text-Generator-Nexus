import os

def process_txt_file(file_path):
    # Try to open the file with UTF-8; if that fails, use Latin-1
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except UnicodeDecodeError:
        with open(file_path, 'r', encoding='latin-1') as file:
            lines = file.readlines()

    # Process each line: convert to lowercase, remove trailing spaces, and add "__" at the end
    processed_lines = [line.lower().rstrip() + "__" for line in lines]

    # Write the processed lines back using the same encoding that worked for reading
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write("\n".join(processed_lines))
    except UnicodeEncodeError:
        with open(file_path, 'w', encoding='latin-1') as file:
            file.write("\n".join(processed_lines))

def main():
    # Get the folder where this script is located
    current_folder = os.path.dirname(os.path.abspath(__file__))

    # Iterate through all .txt files in the folder and process them
    for filename in os.listdir(current_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(current_folder, filename)
            print(f"Processing {filename}...")
            process_txt_file(file_path)

    print("Processing complete!")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
