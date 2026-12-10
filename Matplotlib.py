import matplotlib.pyplot as plt
import numpy as np

# 1. Create the Figure (canvas) and Axes (plot)
fig, ax = plt.subplots(figsize=(8, 4))

# 2. Plot data directly onto the Axes
x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), label="Sine Wave", color="navy")

# 3. Customize using ax.set_* methods
ax.set_title("Object-Oriented Setup")
ax.set_xlabel("Input Feature (X)")
ax.set_ylabel("Target Output (Y)")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()

plt.tight_layout() # Prevents labels from getting cut off
plt.show()






