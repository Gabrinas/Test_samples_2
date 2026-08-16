import matplotlib.pyplot as plt
import numpy as np

# Use Times New Roman, 12pt for all text
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 12

# Data
stages = [
    "Original",
    "HiFi-GAN @27k", "HiFi-GAN @45k", "HiFi-GAN @60k",
    "BigVGAN @1400", "BigVGAN @2800", "BigVGAN @3200"
]

mos = [3.13299074, 1.3602748, 1.36077528, 1.10183318,
       1.41818938, 1.66023422, 1.60361988]

# Bar positions
x = np.arange(len(stages))
width = 0.6

# Create figure
plt.figure(figsize=(10, 6))

bars = plt.bar(x, mos, width, color=['gray','orange','orange','orange','steelblue','steelblue','steelblue'])

# Labels and title
plt.xlabel("Vocoder / Step")
plt.ylabel("Average MOS")
plt.title("Average MOS Comparison of HiFi-GAN and Bigvgan on GC_ENYOR")
plt.xticks(x, stages, rotation=30, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Annotate bars with values
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 0.05,
             f"{height:.3f}", ha='center', va='bottom')

plt.tight_layout()
plt.show()
