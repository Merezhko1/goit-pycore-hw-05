import sys
from enum import Enum


class LogLevel(Enum):
    INFO = "INFO"
    DEBUG = "DEBUG"
    ERROR = "ERROR"
    WARNING = "WARNING"


def parse_log_line(line: str) -> dict:
    parts = line.strip().split(" ", 3)

    if len(parts) < 4:
        raise ValueError(f"Incorrect format log: {line.strip()}")

    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2].upper(),
        "message": parts[3],
    }


def load_logs(file_path: str) -> list:
    logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    logs.append(parse_log_line(line))
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        sys.exit(1)
    except Exception as error:
        print(f"Error reading file: {error}")
        sys.exit(1)

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    level = level.upper()
    return [log for log in logs if log["level"] == level]


def count_logs_by_level(logs: list) -> dict:
    counts = {level.value: 0 for level in LogLevel}

    for log in logs:
        if log["level"] in counts:
            counts[log["level"]] += 1

    return counts


def display_log_counts(counts: dict) -> None:
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    for level in LogLevel:
        print(f"{level.value:<16} | {counts.get(level.value, 0)}")


def is_valid_level(level: str) -> bool:
    return level.upper() in [item.value for item in LogLevel]


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 hw_3/hw_3.py ./hw_3/logfile.txt [log_level]")
        sys.exit(1)

    file_path = sys.argv[1]
    logs = load_logs(file_path)

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if len(sys.argv) > 2:
        level = sys.argv[2].upper()

        if not is_valid_level(level):
            print(f"\nInvalid log level: {level}")
            sys.exit(1)

        filtered_logs = filter_logs_by_level(logs, level)

        print(f"\nLog details for level '{level}':")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()