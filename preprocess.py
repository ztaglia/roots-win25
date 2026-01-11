import pandas as pd
import re

df = pd.read_csv("transactions-2025-08-01-2025-12-19.csv")

expanded_rows = []

for idx, row in df.iterrows():
    desc = row.get("Description")

    if not isinstance(desc, str):
        continue

    # Split items safely
    parts = re.split(r",\s+(?=[A-Z0-9])", desc)

    for part in parts:
        part = part.strip()
        if part == "":
            continue

        # Extract name (ignore quantity value)
        m = re.match(r"(\d+)\s*x\s*(.+)", part, flags=re.IGNORECASE)
        if m:
            name = m.group(2)
        else:
            name = part

        # Clean Square noise
        name = re.sub(r"\s*\(Item\)", "", name)
        name = re.sub(r"\s*\(Regular\)", "", name)

        # Remove everything after " - "
        name = re.sub(r"\s+-\s+.*$", "", name)

        name = name.strip()

        # ONE row per item, quantity always 1
        new_row = row.copy()
        new_row["Item"] = name
        new_row["Quantity"] = 1
        expanded_rows.append(new_row)

items_df = pd.DataFrame(expanded_rows)

items_df.to_csv("roots-win25-updated.csv", index=False)

print(f"Original rows: {len(df)}")
print(f"Item rows: {len(items_df)}")
print(items_df["Item"].value_counts().head(10))
