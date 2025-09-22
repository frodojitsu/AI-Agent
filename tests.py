from functions.write_file import write_file

# Note: For this test to run correctly, you must have a 'calculator' directory
# with the structure described in the lesson.


def main():
    """
    Runs a series of tests on the get_files_info function.
    """
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("-" * 20)

    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("-" * 20)

    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print("-" * 20)


if __name__ == "__main__":
    main()
