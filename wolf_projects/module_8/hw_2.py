import re
from decimal import Decimal
from typing import Callable


def generator_numbers(text: str):
    # Pattern for float and int numbers 
    pattern = r"-?\d+(?:\.\d+)?"


    # Generator for numbers in text
    for match in re.finditer(pattern, text):
        yield Decimal(match.group())


def sum_profit(text: str, func: Callable):
    total = Decimal("0")

    # Count sum in text
    for number in func(text):
        total += number

    return total.quantize(Decimal("0.00"))


# Example text
text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими "
    "надходженнями 27.45 і 324.00 доларів."
)

# Example text1
text1 = (
    "Загальний дохід податківця складається з декількох частин: "
    "2598.31 як основний дохід, доповнений додатковими "
    "надходженнями із хабарів 27013 та 324000.988 доларів. "
    "А розхід -2567.44 на відкати"
)

total_income = sum_profit(text, generator_numbers)
total_income1 = sum_profit(text1, generator_numbers)
print(f"Загальний дохід: {total_income}")
print(f"Загальний дохід: {total_income1}")