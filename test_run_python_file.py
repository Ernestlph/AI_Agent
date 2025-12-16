from functions.run_python_file import run_python_file


def main():
    # --- Test 1: main.py (Usage instructions) ---
    print("Test 1: 'main.py' (No args)")
    print(run_python_file("calculator", "main.py"))
    print("-" * 40)

    # --- Test 2: main.py (Calculation) ---
    print("Test 2: 'main.py' (With args '3 + 5')")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("-" * 40)

    # --- Test 3: tests.py (Running tests) ---
    print("Test 3: 'tests.py'")
    print(run_python_file("calculator", "tests.py"))
    print("-" * 40)

    # --- Test 4: Security Check (Outside dir) ---
    print("Test 4: '../main.py' (Should fail)")
    print(run_python_file("calculator", "../main.py"))
    print("-" * 40)

    # --- Test 5: Non-existent file ---
    print("Test 5: 'nonexistent.py' (Should fail)")
    print(run_python_file("calculator", "nonexistent.py"))
    print("-" * 40)

    # --- Test 6: Invalid extension ---
    print("Test 6: 'lorem.txt' (Should fail)")
    print(run_python_file("calculator", "lorem.txt"))
    print("-" * 40)


if __name__ == "__main__":
    main()
