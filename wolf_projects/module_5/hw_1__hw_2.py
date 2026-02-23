


def total_salary(path: str) -> {int, float}:
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as f:
            for raw_line in f:
                line = raw_line.strip()
                if not line:
                    continue

                parts = line.split(",", 1)
                if len(parts) != 2:
                    raise ValueError("Malformed line")

                salary_str = parts[1]

                try:
                    salary = int(salary_str)
                except ValueError:
                    raise ValueError("Invalid value")

                total += salary
                count += 1

    except FileNotFoundError:
        raise FileNotFoundError("File not found")
    except OSError:
        raise OSError("Cannot read file")

    if count == 0:
        raise ValueError("No found valid rows in the file.")

    average = total / count
    return total, average


res = total_salary(path = "salary.txt")
print(res[0], res[1])


def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 3:
                    raise ValueError("Malformed line")

                cat_id, name, age = parts

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

    except FileNotFoundError:
        raise FileNotFoundError("File not found")
    except OSError:
        raise OSError("Cannot read file")
    except ValueError:
        raise ValueError("Invalid data format")

    return cats


cats_info = get_cats_info("cats.txt")
print(cats_info)

