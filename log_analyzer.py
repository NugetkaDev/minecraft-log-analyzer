
again = "y"
error_count = 0
warning_count = 0
error_logs = list()
warning_logs = list()

while again == "y":
    log_line = input("Paste a log line: ")

    if not log_line.find("/ERROR]") == -1:
        print("Error found!")
        error_count += 1
        error_logs.append(log_line)
    elif not log_line.find("/WARN]") == -1:
        print("Warning found!")
        warning_count += 1
        warning_logs.append(log_line)
    else:
        print("No error or warning found!")

    again = input("Do you want to continue (y/n): ").lower()

print("\nDone!\n")

if error_count == 0:
    print("No errors found.")
else:
    print(f"Errors found: {error_count}")
    for error_log in error_logs:
        print(error_log)

if warning_count == 0:
    print("No warning found.")
else:
    print(f"Warnings found: {warning_count}")
    for warning_log in warning_logs:
        print(warning_log)


