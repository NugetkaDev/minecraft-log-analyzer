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
error_frequency = {}

while again == "y":
    log_line = input("Paste a log line: ")
    total_lines += 1

    if not log_line.find("/ERROR]") == -1:
        print("Error found!")
        error_logs.append(log_line)
        log_stats["ERROR"] += 1
        error_message = log_line.split("]: ", 1)[1]
        error_frequency[error_message] = error_frequency.get(error_message, 0) + 1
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
    percentage = (count / total_lines) * 100
    print(f"{level:<9}: {count:>3} ({percentage:>6.2f}%)")
print()

print("------ ERROR HISTORY ------")
if not error_logs:
    print("No errors found.")
else:
    for error_log in error_logs:
        print(error_log)
    print()

print("------ WARNING HISTORY ------")
if not warning_logs:
    print("No warnings found.")
else:
    for warning_log in warning_logs:
        print(warning_log)
print()

print("------ ERROR FREQUENCY ------")
if not error_frequency:
    print("No errors found.")
else:
    for log_name, times in error_frequency.items():
        print(f"{log_name}: {times}x")

    most = max(error_frequency, key=error_frequency.get)
    most_times = error_frequency[most]

    print()
    print(f"Most frequent error: {most} ({most_times}x)")
