
import pandas as pd
from pathlib import Path


class EmployeeAnalysis:

    def __init__(self, filename):
        self.data = pd.read_csv(filename)

    def display_employees(self):
        print("\n===== EMPLOYEE DATA =====")
        print(self.data.to_string(index=False))

    def average_salary(self):
        average = self.data["Salary"].mean()
        print(f"\nAverage Salary: Rs. {average:.2f}")

    def department_count(self):
        print("\n===== DEPARTMENT-WISE EMPLOYEE COUNT =====")
        print(self.data["Department"].value_counts())

    def filter_employees(self, threshold):
        filtered = self.data[self.data["Salary"] > threshold]

        print(f"\n===== EMPLOYEES EARNING ABOVE Rs. {threshold} =====")
        print(filtered.to_string(index=False))

        return filtered

    def export_results(self, filtered, filename):
        filtered.to_csv(filename, index=False)
        print("\nResults exported successfully!")
        print("Saved to:", filename)


try:
    folder = Path(__file__).resolve().parent

    employee = EmployeeAnalysis(folder / "employees.csv")

    employee.display_employees()
    employee.average_salary()
    employee.department_count()

    threshold = float(input("\nEnter salary threshold: "))

    filtered = employee.filter_employees(threshold)

    employee.export_results(
        filtered, folder / "filtered_employees.csv"
    )

except FileNotFoundError:
    print("Employee CSV file not found.")

except ValueError:
    print("Please enter a valid salary amount.")

except Exception as e:
    print("Error:", e)
