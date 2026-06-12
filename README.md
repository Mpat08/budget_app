# Budget Category Manager

A Python tool for tracking spending across budget categories. Users can deposit funds, make withdrawals, transfer between categories, and visualize spending percentages through a text-based bar chart. Built to practice object-oriented programming, class design, and string formatting in Python.

---

## Installation

No external dependencies required — just Python 3.x and the built-in `math` module.

```bash
# Clone the repository
git clone https://github.com/your-username/budget-category-manager.git

# Navigate into the project folder
cd budget-category-manager
```

---

## Usage

Run the script directly with Python:

```bash
python budget_manager.py
```

### `Category` Class

| Method | Parameters | Description |
|---|---|---|
| `deposit(amount, description)` | float, str (optional) | Adds funds to the category |
| `withdraw(amount, description)` | float, str (optional) | Removes funds if balance allows |
| `get_balance()` | — | Returns the current balance |
| `transfer(amount, destination)` | float, Category | Moves funds to another category |
| `check_funds(amount)` | float | Returns True if balance covers the amount |

### `create_spend_chart(categories)`

Takes a list of `Category` objects and returns a formatted bar chart showing the percentage of total withdrawals per category.

---

## Examples

**Creating categories and making transactions**

<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/47034673-b18e-453f-8f1a-d87f5bc949b5" />


**Checking funds and getting balance**

<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/1273e64e-e720-4a1b-8f93-1cf140868ab2" />

**Generating a spend chart**

<img width="400" height="900" alt="image" src="https://github.com/user-attachments/assets/abc4c18a-c795-401e-9d95-07882862f256" />





---

## License

This project is licensed under the [MIT License](LICENSE). You are free to use, copy, modify, and distribute this project as long as the original license and copyright notice are included.


---

## Contributors

Mayur Patel — Computer Engineering Major at the University of Central Florida
