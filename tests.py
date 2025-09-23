from functions.run_python_file import run_python_file

# Note: For this test to run correctly, you must have a 'calculator' directory
# with the structure described in the lesson.


def main():
    """
    Runs a series of tests on the get_files_info function.
    """
    print(run_python_file("calculator", "main.py"))
    print("-" * 20)

    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("-" * 20)

    print(run_python_file("calculator", "tests.py"))
    print("-" * 20)

    print(run_python_file("calculator", "../main.py"))
    print("-" * 20)

    print(run_python_file("calculator", "nonexistent.py"))
    print("-" * 20)


if __name__ == "__main__":
    main()
