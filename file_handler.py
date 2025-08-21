# file_handler.py
# A simple program to read a file, modify its contents, and save to a new file.
# Includes error handling for missing files.

def main():
    try:
        # Ask the user for input filename
        filename = input("Enter the filename to read: ")

        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Save modified content into a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File has been read successfully!")
        print(f"✅ Modified version saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename.")
    except PermissionError:
        print("❌ Error: Permission denied. Cannot read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
