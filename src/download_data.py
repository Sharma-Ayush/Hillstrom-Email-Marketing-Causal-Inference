import tensorflow_datasets as tfds
import pandas as pd

# Download and load Hillstrom dataset
dataset, info = tfds.load(
    "hillstrom",
    split="train",
    with_info=True
)

# Convert TensorFlow dataset to Pandas
df = tfds.as_dataframe(dataset, info)

# Check dataset dimensions
print(df.shape)

# Preview data
print(df.head())

from pathlib import Path

# Decode byte-string columns
for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].map(
        lambda x: x.decode("utf-8") if isinstance(x, bytes) else x
    )

# Define the destination
# Assumes the notebook runs from the notebooks/ folder
raw_data_path = Path("../data/raw/hillstrom.csv")

# Ensure folder exists
raw_data_path.parent.mkdir(parents=True, exist_ok=True)

# Save as CSV
df.to_csv(raw_data_path, index=False)

print(f"Dataset saved to: {raw_data_path.resolve()}")