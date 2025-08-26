# File Read & Write Challenge + Error Handling Lab

def modify_content(content):
    """
    Modify the file content.
    For example, convert all text to uppercase.
    You can change this logic as needed.
    """
    return content.upper()


def main():
    # Ask user for the filename to read
    filename = input("Enter the name of the file to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content
        modified_content = modify_content(content)

        # Create a new file name
        new_filename = "modified_" + filename

        # Write the modified content to the new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"✅ Success! Modified content saved to {new_filename}")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
