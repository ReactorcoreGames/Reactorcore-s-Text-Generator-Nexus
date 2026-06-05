import os
import json

def create_index():
    # Get the current directory (where the script is located)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # List all .txt files in the current directory
    txt_files = [f for f in os.listdir(current_dir) if f.endswith('.txt')]
    
    # Sort the list alphabetically
    txt_files.sort()
    
    # Write the list to index.json
    with open(os.path.join(current_dir, 'index.json'), 'w') as f:
        json.dump(txt_files, f, indent=2)

    print(f"index.json created with {len(txt_files)} .txt files.")

if __name__ == "__main__":
    create_index()