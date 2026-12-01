#Matplotlib tutorial 1 : Introduction
import matplotlib.pyplot as plt

# Sample data
days = [1, 2, 3, 4, 5, 6, 7]
hours = [1, 2, 1.5, 3, 2.5, 4, 5]

# Set title and labels
plt.title("Hours per day")
plt.xlabel("Days")
plt.ylabel("Hours")

# Plot line chart
plt.plot(days, hours, marker='o', color='blue', linestyle='-', linewidth=2)
plt.show()