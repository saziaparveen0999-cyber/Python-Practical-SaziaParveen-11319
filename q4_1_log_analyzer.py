# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime

SAMPLE_LINES = [
    "2026-12-01 08:00:01 INFO Server started successfully",
    "2026-12-01 08:05:12 INFO User login successful for user admin",
    "2026-12-01 08:10:45 WARNING Disk usage at 85 percent",
    "2026-12-01 08:15:30 INFO Database connection established",
    "2026-12-01 08:20:11 ERROR Failed to connect to payment gateway",
    "2026-12-01 08:25:09 INFO User login successful for user guest",
    "2026-12-01 08:30:00 WARNING Memory usage high on server node",
    "2026-12-01 08:35:44 ERROR Database query timeout on server node",
    "2026-12-01 08:40:19 INFO Backup job started",
    "2026-12-01 08:45:55 INFO Backup job completed successfully",
    "2026-12-01 08:50:23 WARNING Slow response from payment gateway",
    "2026-12-01 08:55:31 INFO Cache cleared successfully",
    "2026-12-01 09:00:02 ERROR Unable to write file to disk",
    "2026-12-01 09:05:17 INFO User logout successful for user admin",
    "2026-12-01 09:10:40 WARNING Disk usage at 90 percent",
    "2026-12-01 09:15:28 INFO Scheduled job started on server node",
    "2026-12-01 09:20:36 ERROR Failed to connect to database",
    "2026-12-01 09:25:50 INFO Scheduled job completed successfully",
    "2026-12-01 09:30:05 WARNING Too many login attempts for user guest",
    "2026-12-01 09:35:21 INFO Server health check passed",
    "2026-12-01 09:40:59 INFO Server shutdown initiated",
    "2026-12-01 09:45:13 INFO Server stopped",
]


def create_log():
    with open("server.log", "w") as f:          # write mode
        for line in SAMPLE_LINES:
            f.write(line + "\n")
    print(f"Created server.log with {len(SAMPLE_LINES)} lines.")


def analyse_log():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    word_counter = Counter()

    with open("server.log", "r") as f:          # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)
            for level in ("INFO", "WARNING", "ERROR"):
                if level in words:
                    levels[level] += 1
            for w in words[3:]:                 # message words only
                cleaned = re.sub(r"[^a-z0-9]", "", w.lower())
                if cleaned:
                    word_counter[cleaned] += 1

    return total_lines, total_words, total_chars, levels, word_counter.most_common(5)


def write_report(stats):
    total_lines, total_words, total_chars, levels, top5 = stats
    with open("report.txt", "w") as f:
        f.write("=" * 40 + "\n")
        f.write("         SERVER LOG REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {total_lines}\n")
        f.write(f"Total words      : {total_words}\n")
        f.write(f"Total characters : {total_chars}\n\n")
        f.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {levels[level]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (word, count) in enumerate(top5, 1):
            f.write(f"  {rank}. {word:<12} {count}\n")
    print("Report written to report.txt")


def append_audit():
    with open("audit.txt", "a") as f:           # append mode
        f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print("Audit entry appended to audit.txt")


def main():
    create_log()
    stats = analyse_log()
    write_report(stats)
    append_audit()
    with open("report.txt") as f:
        print("\n" + f.read())


if __name__ == "__main__":
    main()
