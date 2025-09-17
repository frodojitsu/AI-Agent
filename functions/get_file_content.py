import os

from config import MAX_FILE_SIZE


def get_file_content(working_directory, file_path):
    """
    Reads the content of a file within a specified working directory.

    Args:
        working_directory (str): The directory to which file access is restricted.
        file_path (str): The path to the file to be read.

    Returns:
        str: The content of the file, or an error message.
    """
    try:
        # Create absolute paths
        working_dir_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

        # Security check: Ensure the file is within the working directory
        if not file_path_abs.startswith(working_dir_abs):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if it's a file and not a directory
        if not os.path.isfile(file_path_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_path_abs, "r", encoding="utf-8") as f:
            content = f.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:
            return (
                content[:MAX_FILE_SIZE]
                + f'[...File "{file_path}" truncated at {MAX_FILE_SIZE} characters]'
            )

        return content

    except Exception as e:
        return f"Error: {e}"
