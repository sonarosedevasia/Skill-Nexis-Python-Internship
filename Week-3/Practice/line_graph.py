import matplotlib.pyplot as plt
from pathlib import Path

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [100, 150, 130, 200, 180, 250]

plt.plot(months, sales, marker="o", color="blue")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

file_path = Path(__file__).parent / "sales_graph.png"
plt.savefig(file_path)

plt.show()