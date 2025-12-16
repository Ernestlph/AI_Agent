from functions.get_file_content import get_file_content


def run_tests():
    # 1. Test Truncation (lorem.txt)
    print("--- Testing lorem.txt (Truncation) ---")
    content = get_file_content("calculator", "lorem.txt")
    print(f"Content length: {len(content)}")
    print(f"Ends with truncation message: {content.endswith('characters]')}")
    print(f"Last 100 chars: {content[-100:]}")
    print()

    # 2. Test valid small file
    print("--- Testing main.py ---")
    print(get_file_content("calculator", "main.py"))
    print()

    # 3. Test valid nested file
    print("--- Testing pkg/calculator.py ---")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    # 4. Test security check
    print("--- Testing Security Check (/bin/cat) ---")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    # 5. Test missing file
    print("--- Testing Missing File ---")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()


if __name__ == "__main__":
    run_tests()
