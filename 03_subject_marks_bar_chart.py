import matplotlib.pyplot as plt

# 1. Data: Comparing marks across different subjects
subjects = ["Math", "Physics", "Chemistry", "Computer Science", "English"]
marks = [88, 76, 82, 95, 79]

# Custom colors for each bar
bar_colors = ["#4CAF50", "#2196F3", "#FF9800", "#9C27B0", "#F44336"]

# 2. Create the figure and bar chart
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, marks, color=bar_colors, width=0.5, edgecolor="black")

# 3. Add value labels on top of each bar
for bar in bars:
    yval = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        yval + 1.5,
        f"{yval}%",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )

# 4. Customize labels, title, limits, and grid
plt.title("Student Performance Across Subjects", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Subjects", fontsize=12)
plt.ylabel("Marks (%)", fontsize=12)
plt.ylim(0, 110)  # Extra space at the top for text labels
plt.grid(axis="y", linestyle="--", alpha=0.6)

# 5. Display the plot
plt.tight_layout()
plt.show()