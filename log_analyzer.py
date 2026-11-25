
again = "y"
error_count = 0
warning_count = 0

while again == "y":
    log_line = input("Paste a log line: ")

    if not log_line.find("/ERROR]") == -1:
        print("Error found!")
        error_count += 1
    elif not log_line.find("/WARN]") == -1:
        print("Warning found!")
        warning_count += 1
    else:
        print("No error or warning found!")

    again = input("Do you want to continue (y/n): ").lower()

print("\nDone!\n")

error_found = "No errors found." if error_count == 0 else f"Errors found: {error_count}"
print(error_found)
warning_found = "No warnings found." if warning_count == 0 else f"Warnings found: {warning_count}"
print(warning_found)
