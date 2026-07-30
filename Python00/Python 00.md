#status/completed  
# 42 Subject: Growing Code - Python Fundamentals

## 📚 Theory & Rules

* [cite_start]**Version:** Python 3.10+[cite: 87].
* [cite_start]**Linting:** Code must comply with `flake8` standards[cite: 88].
* [cite_start]**Structure:** Each exercise must be in its own file containing *only* the requested function[cite: 89, 90]. 
* [cite_start]**Execution:** Do not write main programs or `if __name__ == "__main__":` blocks. [cite_start]The functions should handle input and output directly[cite: 78].
* [cite_start]**Testing:** Use the provided `main.py` helper script to test your functions (`python3 main.py`)[cite: 81, 82, 253].
* [cite_start]**Types:** Type hints are optional (but recommended) for ex0-ex6, and strictly required for ex7[cite: 94]. [cite_start]Verify typing with `mypy`[cite: 243].
* [cite_start]**Edge Cases:** Undefined behavior for negative numbers or invalid inputs—you do not need to handle these unless explicitly requested[cite: 92, 93].
* [cite_start]**AI Policy:** Use AI to reduce tedious tasks and brainstorm, but thoroughly verify and peer-review the output[cite: 28, 36, 37]. [cite_start]Do not blindly copy-paste code you cannot explain[cite: 58].

---

## 📝 Exercises Breakdown

### ex0: ft_hello_garden
* [cite_start]**File:** `ft_hello_garden.py` [cite: 102]
* [cite_start]**Authorized:** `print()` [cite: 103]
* [cite_start]**Task:** Write `ft_hello_garden()` to print exactly `Hello, Garden Community!`[cite: 104, 105].

### ex1: ft_garden_name
* [cite_start]**File:** `ft_garden_name.py` [cite: 116]
* [cite_start]**Authorized:** `input()`, `print()` [cite: 117]
* [cite_start]**Task:** Write `ft_garden_name()` to ask for a garden name via input, then print it alongside a fixed status message: `Status: Growing well!`[cite: 118, 121, 124].

### ex2: ft_plot_area
* [cite_start]**File:** `ft_plot_area.py` [cite: 131]
* [cite_start]**Authorized:** `input()`, `int()`, `print()` [cite: 132]
* [cite_start]**Task:** Write `ft_plot_area()` to ask for length and width, calculate the area, and print the result[cite: 134, 135].

### ex3: ft_harvest_total
* [cite_start]**File:** `ft_harvest_total.py` [cite: 144]
* [cite_start]**Authorized:** `input()`, `int()`, `print()` [cite: 144]
* [cite_start]**Task:** Write `ft_harvest_total()` to ask for the weight of 3 separate harvests and print the total sum[cite: 145, 150].

### ex4: ft_plant_age
* [cite_start]**File:** `ft_plant_age.py` [cite: 159]
* [cite_start]**Authorized:** `input()`, `int()`, `print()` [cite: 160]
* **Task:** Write `ft_plant_age()`. If the age is strictly greater than 60, print `Plant is ready to harvest!`. [cite_start]Otherwise, print `Plant needs more time to grow.`[cite: 161, 163, 166].

### ex5: ft_water_reminder
* [cite_start]**File:** `ft_water_reminder.py` [cite: 175]
* [cite_start]**Authorized:** `input()`, `int()`, `print()` [cite: 175]
* **Task:** Write `ft_water_reminder()`. If days since last watering is > 2, print `Water the plants!`. [cite_start]Otherwise, print `Plants are fine`[cite: 176, 177].

### ex6: Count to Harvest
* [cite_start]**Files:** `ft_count_harvest_iterative.py`, `ft_count_harvest_recursive.py` [cite: 191]
* [cite_start]**Authorized:** `input()`, `int()`, `print()`, `range()`, defining helper functions [cite: 191]
* [cite_start]**Task:** Write both an iterative and a recursive function to count from 1 to a given number of days, printing `Day X` for each, ending with `Harvest time!`[cite: 192, 195, 200].
* [cite_start]*Note:* For recursion, you may use nested helpers, default parameters, or separate helper functions[cite: 214, 216].

### ex7: Seed Inventory
* [cite_start]**File:** `ft_seed_inventory.py` [cite: 224]
* [cite_start]**Authorized:** `print()`, string methods [cite: 224]
* [cite_start]**Task:** Write `ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:`[cite: 231]. 
* [cite_start]**Logic:** Capitalize the `seed_type`[cite: 237]. Match the `unit` to output specific strings for "packets", "grams", or "area". For any other unit, print exactly `Unknown unit type`[cite: 240, 241].
