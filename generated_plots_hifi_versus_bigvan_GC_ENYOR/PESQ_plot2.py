import matplotlib.pyplot as plt
import numpy as np

# Use Times New Roman, 12pt for all text
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 12

# Data
models = ["HiFi-GAN @27k", "HiFi-GAN @45k", "HiFi-GAN @60k",
          "BigVGAN @1400", "BigVGAN @2800", "BigVGAN @3200"]

pesq = [1.024428, 1.025130, 1.024992, 1.107960, 1.237970, 1.328890]
stoi = [0.628178, 0.632408, 0.631924, 0.700956, 0.779226, 0.771676]

# Bar positions
x = np.arange(len(models))
width = 0.35  # width of each bar

# Create figure
plt.figure(figsize=(10, 6))

# Bars for PESQ and STOI
pesq_bars = plt.bar(x - width/2, pesq, width, label='Average PESQ', color='orange')
stoi_bars = plt.bar(x + width/2, stoi, width, label='Average STOI', color='steelblue')

# Labels and title
plt.xlabel("Vocoder/Step")
plt.ylabel("Score")
plt.title("Average PESQ & STOI Comparison of HiFi-GAN and Bigvgan on GC_ENYOR")
plt.xticks(x, models, rotation=30, ha='right')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Annotate bars with values
for bars in [pesq_bars, stoi_bars]:
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, height + 0.005,
                 f"{height:.3f}", ha='center', va='bottom')

plt.tight_layout()
plt.show()
