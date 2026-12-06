import sys
from datetime import datetime


def main():
    print("=" * 40)
    print("TEN PYTHON DEVELOPMENT")
    print("DAY 1 - TASK 1")
    print("=" * 40)

    print(f"Python Version: {sys.version}")
    print(f"Execution Date: {datetime.now()}")

    print("\nEnvironment Setup Successful!")
    print("Project is ready for development.")


if __name__ == "__main__":
    main()