import os


def write_file(working_directory, file_path, content):
    # Ensure the file_path is within the working_directory, return an error if not
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_directory):
        return {
            f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        }
    # Create file_path directories if they do not exist
    os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
    # Overwrite contents of the file with content
    with open(abs_file_path, "w") as f:
        f.write(content)
    return {f'Successfully wrote to "{file_path}" ({len(content)} characters written)'}
