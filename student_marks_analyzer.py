import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

# Function to calculate total, average, and grade
def calculate():
    try:
        # Take input from entry boxes
        marks = [
            float(entry1.get()),
            float(entry2.get()),
            float(entry3.get()),
            float(entry4.get()),
            float(entry5.get())
        ]

        # Use numpy for calculations
        marks_array = np.array(marks)
        total = np.sum(marks_array)
        average = np.mean(marks_array)

        # Determine grade
        if average >= 90:
            grade = 'A+'
        elif average >= 80:
            grade = 'A'
        elif average >= 70:
            grade = 'B'
        elif average >= 60:
            grade = 'C'
        elif average >= 50:
            grade = 'D'
        else:
            grade = 'F'

        # Display result
        result_label.config(
            text=f"Total Marks: {total}\nAverage: {average:.2f}\nGrade: {grade}"
        )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric marks!")

# Function to show bar chart
def show_chart():
    try:
        subjects = ["Python", "ADBMS", "Web-programming", "ACN", "Computing-aptitude"]
        marks = [
            float(entry1.get()),
            float(entry2.get()),
            float(entry3.get()),
            float(entry4.get()),
            float(entry5.get())
        ]

        plt.bar(subjects, marks)
        plt.title("Student Marks Chart")
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.show()

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric marks!")

# Create main window
window = tk.Tk()
window.title("Student Marks Analyzer")
window.geometry("400x500")
window.config(bg="#f2f2f2")

# Heading label
title = tk.Label(window, text="Student Marks Analyzer", font=("Arial", 18, "bold"), bg="#f2f2f2", fg="#2c3e50")
title.pack(pady=10)

# Subject labels and entries
tk.Label(window, text="Python:", font=("Arial", 12), bg="#f2f2f2").pack()
entry1 = tk.Entry(window, width=10)
entry1.pack()

tk.Label(window, text="ADBMS:", font=("Arial", 12), bg="#f2f2f2").pack()
entry2 = tk.Entry(window, width=10)
entry2.pack()

tk.Label(window, text="Web-programming:", font=("Arial", 12), bg="#f2f2f2").pack()
entry3 = tk.Entry(window, width=10)
entry3.pack()

tk.Label(window, text="ACN:", font=("Arial", 12), bg="#f2f2f2").pack()
entry4 = tk.Entry(window, width=10)
entry4.pack()

tk.Label(window, text="Computing-aptitude", font=("Arial", 12), bg="#f2f2f2").pack()
entry5 = tk.Entry(window, width=10)
entry5.pack()

# Buttons
calc_btn = tk.Button(window, text="Calculate Result", command=calculate, bg="#3498db", fg="white", font=("Arial", 12), width=18)
calc_btn.pack(pady=10)

chart_btn = tk.Button(window, text="Show Chart", command=show_chart, bg="#27ae60", fg="white", font=("Arial", 12), width=18)
chart_btn.pack(pady=5)

# Result label
result_label = tk.Label(window, text="", font=("Arial", 13), bg="#f2f2f2", fg="#2c3e50")
result_label.pack(pady=15)

# Exit button
exit_btn = tk.Button(window, text="Exit", command=window.destroy, bg="#e74c3c", fg="white", font=("Arial", 12), width=10)
exit_btn.pack(pady=10)

# Run the GUI
window.mainloop()
