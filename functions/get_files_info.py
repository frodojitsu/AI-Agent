import os


def get_files_info(working_directory, directory="."):
    """
    Lists the contents of a directory and its metadata.

    Args:
        working_directory: The root directory where the agent is allowed to operate.
        directory: The relative path within the working directory to list.

    Returns:
        A string listing the contents of the directory or an error message.
    """
    try:
        # Create the full path and validate it's within the working directory
        full_path = os.path.abspath(os.path.join(working_directory, directory))
        working_dir_abs = os.path.abspath(working_directory)

        if not full_path.startswith(working_dir_abs):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if the path is a directory
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        # Get directory contents and format the output
        items = os.listdir(full_path)
        output_lines = []
        for item in items:
            item_path = os.path.join(full_path, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            output_lines.append(
                f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: {e}"
