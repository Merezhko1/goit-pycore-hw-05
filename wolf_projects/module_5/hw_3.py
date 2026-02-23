import sys
from pathlib import Path
from colorama import init, Fore, Style


def print_directory_tree(path: Path, prefix: str = ""):
    try:
        items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
    except OSError:
        print(f"{Fore.RED}┗ [Access denied]{Style.RESET_ALL}")
        return

    for index, item in enumerate(items):
        is_last = index == len(items) - 1
        connector = "┗ " if is_last else "┣ "
        next_prefix = prefix + ("  " if is_last else "┃ ")

        if item.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
            print_directory_tree(item, next_prefix)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")


def main():
    init(autoreset=True)

    try:
        if len(sys.argv) != 2:
            print(f"{Fore.RED} Usage: python /Users/merezhkooleksandr/wolf_projects/module_5/hw_3.py {Style.RESET_ALL}")
            return

        dir_path = Path(sys.argv[1])

        if not dir_path.exists():
            print(f"{Fore.RED} Зath does not exist ")
            return

        if not dir_path.is_dir():
            print(f"{Fore.RED} This is not a directory")
            return

        print_directory_tree(dir_path)

    except Exception:
        print(f"{Fore.RED} Unexpected error")
        return


if __name__ == "__main__":
    main()