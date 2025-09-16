from functions.get_files_info import get_files_info

# Note: For this test to run correctly, you must have a 'calculator' directory
# with the structure described in the lesson.


def main():
    """
    Runs a series of tests on the get_files_info function.
    """
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print("-" * 20)

    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print("-" * 20)

    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print("-" * 20)

    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"))
    print("-" * 20)


if __name__ == "__main__":
    main()
