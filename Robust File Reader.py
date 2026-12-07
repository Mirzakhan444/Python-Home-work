# ==========================================
# Safe Document Reader
# ==========================================


# Custom exception
class DocumentReadError(Exception):
    """Raised when a document cannot be read."""
    pass


# ==========================================
# Read document
# ==========================================

def read_document(filename: str) -> str:
    """
    Read a text document using UTF-8 encoding.

    Low-level file errors are converted into
    DocumentReadError.
    """

    try:
        # Context manager automatically closes the file
        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            content = file.read()

    except FileNotFoundError as error:
        raise DocumentReadError(
            f"File not found: {filename}"
        ) from error

    except PermissionError as error:
        raise DocumentReadError(
            f"Permission denied: {filename}"
        ) from error

    except UnicodeDecodeError as error:
        raise DocumentReadError(
            f"File is not valid UTF-8: {filename}"
        ) from error

    else:
        # This executes only when no exception occurred
        return content


# ==========================================
# Main User Interface
# ==========================================

def main() -> None:

    filename = input(
        "Enter the filename to read: "
    ).strip()

    try:
        content = read_document(filename)

    except DocumentReadError as error:
        print(f"Error: {error}")

    else:
        # Display content only if reading succeeded
        print("\n===== FILE CONTENT =====")
        print(content)

        print("\nFile read successfully.")


# ==========================================
# Run program
# ==========================================

if __name__ == "__main__":
    main()
