import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# 1. Set the style for a professional look
sns.set_style("whitegrid")
sns.set_context("talk") # Suitable for presentations

# 2. Generate synthetic data
np.random.seed(42)
n_points = 200

# Generate Acquisition Cost (AC) - normally distributed around $50 with some variance
acquisition_cost = np.random.normal(loc=50, scale=15, size=n_points)
acquisition_cost = np.clip(acquisition_cost, 10, 100) # Ensure no negative or extreme costs

# Generate Customer Lifetime Value (CLV) - positively correlated with AC, but with noise
# Assume higher acquisition cost (better targeting) leads to higher CLV
lifetime_value = 3.5 * acquisition_cost + np.random.normal(loc=0, scale=40, size=n_points)
lifetime_value = np.clip(lifetime_value, 50, 500) # Ensure reasonable CLV range

# Create a categorical variable for 'Customer Segment' to add color depth
segments = np.random.choice(['High Value', 'Standard', 'Budget'], size=n_points, p=[0.2, 0.5, 0.3])

df = pd.DataFrame({
    'Acquisition Cost': acquisition_cost,
    'Lifetime Value': lifetime_value,
    'Segment': segments
})

# 3. Create the Scatterplot
# We need exactly 512x512 pixels.
# Matplotlib dpi defaults to 100 usually, but can vary.
# To get 512x512, we can set figsize=(8, 8) and dpi=64 (8*64 = 512).
plt.figure(figsize=(8, 8)) 

scatter = sns.scatterplot(
    data=df,
    x='Acquisition Cost',
    y='Lifetime Value',
    hue='Segment',
    style='Segment',
    palette='viridis',
    s=100, # Marker size
    alpha=0.7 # Transparency
)

# 4. Customize the plot
plt.title('Customer Lifetime Value vs. Acquisition Cost', fontsize=16, pad=20)
plt.xlabel('Customer Acquisition Cost ($)', fontsize=14)
plt.ylabel('Customer Lifetime Value ($)', fontsize=14)
plt.legend(title='Customer Segment', bbox_to_anchor=(1.05, 1), loc='upper left')

# Adjust layout to make sure everything fits
plt.tight_layout()

# 5. Save the chart
# dpi=64 with figsize=(8,8) results in 512x512 pixels
plt.savefig('chart.png', dpi=64, bbox_inches='tight')
print("Chart saved as chart.png with dimensions 512x512 (approx, depending on tight_layout)")

# To strictly ensure 512x512 without whitespace issues from tight_layout, 
# we can force the figure size and save without tight_layout if needed, 
# but tight_layout is usually preferred for readability. 
# Let's verify dimensions if possible or stick to the requested parameters.
# The prompt specifically asked for: plt.figure(figsize=(8, 8)) and plt.savefig(..., dpi=64, bbox_inches='tight')
# Note: bbox_inches='tight' might slightly alter the final pixel count by cropping whitespace.
# If exact 512x512 is a hard constraint, we should remove bbox_inches='tight'.
# However, the prompt explicitly said: "Save chart: Use plt.savefig('chart.png', dpi=64, bbox_inches='tight')"
# So we will follow the prompt's instruction.
