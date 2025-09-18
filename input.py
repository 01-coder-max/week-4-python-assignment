def file_read_write():
    try:
        # Ask the user for a filename
        filename = input("Enter the filename to read: ")

        # Try opening the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new file name
        new_filename = "modified_" + filename

        # Write modified content to new file
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"✅ Successfully created '{new_filename}' with modified content.")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the program
file_read_write()