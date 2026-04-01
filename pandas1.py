import numpy as np
import matplotlib.pyplot as plt

# Data for plotting
x = np.linspace(0, 10, 100)  # 100 points from 0 to 10
y = np.sin(x)  # Sine function

# Creating a line plot
plt.figure(figsize=(10, 6))
plt.plot(x, y, label='Sine Wave', color='blue')  # Line plot
plt.title('Line Plot of Sine Function')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.axhline(0, color='black', linewidth=0.5, ls='--')  # Horizontal line at y=0
plt.axvline(0, color='black', linewidth=0.5, ls='--')  # Vertical line at x=0
plt.grid()
plt.legend()
plt.show()
