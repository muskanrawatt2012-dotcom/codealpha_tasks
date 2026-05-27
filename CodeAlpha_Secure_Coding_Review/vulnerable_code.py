import os
def execute_system_diagnostic():
    user_provided_ip = input("Enter node IP to ping: ")
    os.system("ping -c 2 " + user_provided_ip)
if __name__ == "__main__":
    execute_system_diagnostic()
