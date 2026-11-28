again = "y"
error_logs = []
warning_logs = []
total_lines = 0
log_stats = {
    "ERROR": 0,
    "WARN": 0,
    "INFO": 0,
    "UNKNOWN": 0
}

while again == "y":
    log_line = input("Paste a log line: ")
    total_lines += 1

    if not log_line.find("/ERROR]") == -1:
        print("Error found!")
        error_logs.append(log_line)
        log_stats["ERROR"] += 1
    elif not log_line.find("/WARN]") == -1:
        print("Warning found!")
        warning_logs.append(log_line)
        log_stats["WARN"] += 1
    elif not log_line.find("/INFO]") == -1:
        print("Info found!")
        log_stats["INFO"] += 1
    else:
        print("Unknown message!")
        log_stats["UNKNOWN"] += 1

    again = input("Do you want to continue (y/n): ").lower()

print("\nDone!\n")

print("------ LOG STATISTICS ------")
print(f"Total lines: {total_lines}")
for level, count in log_stats.items():
    print(f"{level}: {count}")
print()

print("------ ERROR HISTORY ------")
for error_log in error_logs:
    print(error_log)
print()

print("------ WARNING HISTORY ------")
for warning_log in warning_logs:
    print(warning_log)

