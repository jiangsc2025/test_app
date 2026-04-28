import sys
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 app.py <message>")
        sys.exit(1)

    message = sys.argv[1]
    output_file = "data/output.txt"

    # Ensure data directory exists (in case it's deleted)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    print(f"[App] Writing message: '{message}' to {output_file}")
    with open(output_file, "w") as f:
        f.write(message)

    if os.path.exists(output_file):
        with open(output_file, "r") as f:
            content = f.read()
            print(f"[App] Verified content in file: '{content}'")
            print(f"[App] Character count: {len(content)}")
    else:
        print("[App] Error: File was not created!")
        sys.exit(1)

if __name__ == '__main__':
    main()