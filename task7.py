import tkinter as tk
from tkinter import messagebox

class BudgetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Budget Advisor")
        self.income = 0
        self.expenses = {}

        # ---- Income Entry ----
        tk.Label(root, text="Add Income:").grid(row=0, column=0, pady=5)
        self.income_entry = tk.Entry(root)
        self.income_entry.grid(row=0, column=1)
        tk.Button(root, text="Add Income", command=self.add_income).grid(row=0, column=2, padx=5)

        # ---- Expense Entry ----
        tk.Label(root, text="Expense Category:").grid(row=1, column=0, pady=5)
        self.category_entry = tk.Entry(root)
        self.category_entry.grid(row=1, column=1)
        
        tk.Label(root, text="Expense Amount:").grid(row=2, column=0, pady=5)
        self.amount_entry = tk.Entry(root)
        self.amount_entry.grid(row=2, column=1)
        tk.Button(root, text="Add Expense", command=self.add_expense).grid(row=2, column=2, padx=5)

        # ---- Display & Suggestion ----
        tk.Button(root, text="Show Summary", command=self.show_summary).grid(row=3, column=0, columnspan=3, pady=10)
        self.result_label = tk.Label(root, text="", justify="left")
        self.result_label.grid(row=4, column=0, columnspan=3)

    def add_income(self):
        try:
            amount = float(self.income_entry.get())
            self.income += amount
            messagebox.showinfo("Success", f"Added income: ₹{amount}")
            self.income_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")

    def add_expense(self):
        category = self.category_entry.get()
        try:
            amount = float(self.amount_entry.get())
            self.expenses[category] = self.expenses.get(category, 0) + amount
            messagebox.showinfo("Success", f"Added expense: {category} ₹{amount}")
            self.category_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")

    def show_summary(self):
        total_expense = sum(self.expenses.values())
        balance = self.income - total_expense

        summary = f"Total Income: ₹{self.income}\nTotal Expenses: ₹{total_expense}\nBalance: ₹{balance}\n\nExpense Breakdown:\n"
        for category, amt in self.expenses.items():
            summary += f"{category}: ₹{amt}\n"

        # ---- Suggestion ----
        suggestion = "\nSuggestions:\n"
        if total_expense > self.income:
            suggestion += "- You are overspending! Cut down unnecessary costs.\n"
        elif balance < self.income * 0.2:
            suggestion += "- Try to save at least 20% of your income.\n"
        else:
            suggestion += "- Good job! You're managing well.\n"

        self.result_label.config(text=summary + suggestion)

# ---- Run GUI ----
root = tk.Tk()
app = BudgetApp(root)
root.mainloop()
