import os
import shutil

def move_images():
    # 1. Define the source and destination paths
    # '.' means the current folder where your script is located
    source_dir = "./" 
    destination_dir = "./Moved_Images"

    # 2. Create the destination folder if it doesn't exist
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)
        print(f"Created folder: {destination_dir}")

    # 3. List all files in the current directory
    files = os.listdir(source_dir)
    
    count = 0
    for file in files:
        # 4. Check if the file ends with .jpg or .jpeg
        if file.lower().endswith((".jpg", ".jpeg")):
            # Construct full file paths
            source_path = os.path.join(source_dir, file)
            destination_path = os.path.join(destination_dir, file)

            # 5. Move the file
            shutil.move(source_path, destination_path)
            print(f"Moved: {file}")
            count += 1

    if count == 0:
        print("No .jpg files found to move.")
    else:
        print(f"Success! Moved {count} images to '{destination_dir}'.")

if __name__ == "__main__":
    move_images()