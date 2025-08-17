# analysis.py
# Author: Sana Bint Salim
# Email: 24f1000823@ds.study.iitm.ac.in

import marimo as mo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------
# Cell 1: Generate sample data
# --------------------------
x = np.linspace(0, 10, 100)
y = 2 * x + np.random.normal(0, 2, 100)

# --------------------------
# Cell 2: Define interactive slider
# --------------------------
slider = mo.ui.slider(10, 100, value=30)

# --------------------------
# Cell 3: Plot depending on slider
# --------------------------
def scatter_plot(size):
    fig, ax = plt.subplots()
    ax.scatter(x, y, s=size, alpha=0.6, c="blue")
    ax.set_xlabel("X variable")
    ax.set_ylabel("Y variable")
    ax.set_title("Interactive Scatter Plot")
    return fig

plot_output = scatter_plot(slider.value)

# --------------------------
# Cell 4: Dynamic Markdown
# --------------------------
mo.md(f"### Marker Size: {slider.value}  \n{'🔵' * (slider.value // 10)}")

# --------------------------
# Cell 5: Show results
# --------------------------
plot_output
slider

