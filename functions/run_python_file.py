import os
import subprocess
import sys

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    # Ensure the file_path is within the working_directory, return an error if not
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_directory):
        return {
            f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        }
    if not os.path.isfile(abs_file_path):
        return {f'Error: File "{file_path}" not found.'}
    if not file_path.endswith(".py"):
        return {f'Error: File "{file_path}" is not a Python file.'}

    # Run the Python file and capture output and errors
    try:
        result = subprocess.run(
            [sys.executable, abs_file_path] + args,
            cwd=abs_working_directory,
            capture_output=True,
            text=True,
            timeout=30,  # Prevent hanging processes
        )
        output = result.stdout
        error = result.stderr
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        elif result is None:
            return "No output produced"
        return f"STDOUT:\n{output}\nSTDERR:\n{error}"
    except subprocess.TimeoutExpired:
        return f'Error: Running "{file_path}" timed out'
    except Exception as e:
        return f"Error: executing Python file: {str(e)}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="A list of arguments to pass to the Python script.",
            ),
        },
        required=["file_path"],
    ),
)
