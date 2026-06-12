import math
 
class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
 
    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})
 
    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False
 
    def get_balance(self):
        return sum(entry['amount'] for entry in self.ledger)
 
    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {destination.name}')
            destination.deposit(amount, f'Transfer from {self.name}')
            return True
        return False
 
    def check_funds(self, amount):
        return amount <= self.get_balance()
 
    def __str__(self):
        title = self.name.center(30, '*')
        lines = [title]
        for entry in self.ledger:
            desc = entry['description'][:23].ljust(23)
            amount = f"{entry['amount']:.2f}"[:7].rjust(7)
            lines.append(f"{desc}{amount}")
        lines.append(f"Total: {self.get_balance():.2f}")
        return '\n'.join(lines)
 
 
def create_spend_chart(categories):
    withdrawals = [sum(-e['amount'] for e in cat.ledger if e['amount'] < 0) for cat in categories]
    grand_total = sum(withdrawals)
    percentages = [math.floor(w / grand_total * 10) * 10 for w in withdrawals]

    rows = ["Percentage spent by category"]

    for level in range(100, -1, -10):
        bars = "".join(" o " if p >= level else "   " for p in percentages)
        rows.append(f"{level:3}|{bars} ")

    rows.append("    " + "-" * (len(categories) * 3 + 1))

    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        chars = "".join(" " + (cat.name[i] if i < len(cat.name) else " ") + " " for cat in categories)
        rows.append(f"    {chars} ")

    return "\n".join(rows)





