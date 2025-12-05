# Email: 23f1000780@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive data analysis.

import marimo as mo
import numpy as np
import pandas as pd

# Cell 1: Create sample dataset (documenting data flow: dataset -> slider -> filtered output)
df = pd.DataFrame({
    "x": np.arange(0, 50),
    "y": np.random.randn(50).cumsum()
})
df
# Cell 2: Interactive slider widget
# Data flow: slider → controls cutoff value
cutoff_slider = mo.ui.slider(start=0, stop=49, value=25, label="Select cutoff point")
cutoff_slider
# Cell 3: Derived data using variable dependency
# Data flow: df + slider → filtered_df
filtered_df = df[df["x"] <= cutoff_slider.value]
filtered_df
# Cell 4: Dynamic markdown based on slider state
# Data flow: slider -> dynamic markdown
mo.md(f"""
### 📊 Interactive Data Summary  
Cutoff Selected: **{cutoff_slider.value}**

Rows displayed: **{len(filtered_df)}**

The chart/data above updates automatically based on the slider.
""")
