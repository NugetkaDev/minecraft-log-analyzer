
again = "y"

while again == "y":
    log_line = input("Paste a log line: ")

    if not log_line.find("/ERROR]") == -1:
        print("Error found!")
    elif not log_line.find("/WARN]") == -1:
        print("Warning found!")
    else:
        print("No error or warning found!")

    again = input("Do you want to continue (y/n): ").lower()

print("Done!")
