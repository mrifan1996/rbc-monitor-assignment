import csv

# Read sales data
with open("sales-data.csv", newline="") as f:
    reader = list(csv.DictReader(f))

# Calculate price per square foot safely
valid_rows = []
for r in reader:
    try:
        sqft = float(r["sq__ft"])
        price = float(r["price"])
        if sqft > 0:
            r["PricePerSqFt"] = price / sqft
            valid_rows.append(r)
        else:
            pass
    except ValueError:
        pass

# Compute average price per square foot
prices_per_sqft = [r["PricePerSqFt"] for r in valid_rows]
avg_price = sum(prices_per_sqft) / len(prices_per_sqft)

# Filter rows below average
filtered = [r for r in valid_rows if r["PricePerSqFt"] < avg_price]

# Write new CSV
with open("filtered-sales.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=valid_rows[0].keys())
    writer.writeheader()
    writer.writerows(filtered)

print(f"Average PricePerSqFt: {avg_price:.2f}")
print(f"Filtered {len(filtered)} properties below average")
