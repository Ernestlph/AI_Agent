from functions.write_file import write_file


def main():
    # --- Test 1: Overwrite existing file ---
    print("Test 1: Overwriting 'lorem.txt'...")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("-" * 30)

    # --- Test 2: Create new file in subdirectory ---
    print("Test 2: Creating 'pkg/morelorem.txt'...")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("-" * 30)

    # --- Test 3: Security check (Write outside directory) ---
    print("Test 3: Writing to '/tmp/temp.txt' (Should fail)...")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


if __name__ == "__main__":
    main()
