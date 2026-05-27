import subprocess
import re
import sys
def execute_safe_diagnostic():
    untrusted_input = input("Enter node IP to ping: ")
    if not re.match(r"^[a-zA-Z0-9.-]+$", untrusted_input):
        print("Invalid input detected.")
        sys.exit()
    try:
        execution_output = subprocess.run(["ping", "-c", "2", untrusted_input], capture_output=True, text=True, check=True)
        print(execution_output.stdout)
    except subprocess.CalledProcessError:
        print("Execution failed.")
if __name__ == "__main__":
    execute_safe_diagnostic()
