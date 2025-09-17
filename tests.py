from functions.get_file_content import get_file_content

# Note: For this test to run correctly, you must have a 'calculator' directory
# with the structure described in the lesson.


def main():
    """
    Runs a series of tests on the get_files_info function.
    """
    print(get_file_content("calculator", "main.py"))
    print("-" * 20)

    print(get_file_content("calculator", "pkg/calculator.py"))
    print("-" * 20)

    print(get_file_content("calculator", "/bin/cat"))
    print("-" * 20)

    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print("-" * 20)


if __name__ == "__main__":
    main()
