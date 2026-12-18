
# Create 2,503 artificial customer records
records = [
    {"customer_id": f"TEST-{number}"}
    for number in range(1, 2504)
]

# Set the batch size
batch_size = 1000

# Count the records
total_records = len(records)

# Process records in batches
for start in range(0, total_records, batch_size):
    batch = records[start:start + batch_size]

    print(f"Batch starting at index {start}: {len(batch)} records")

print("Total records:", total_records)
