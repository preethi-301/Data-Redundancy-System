# Data Redundancy Removal System

# Sample data
data = ["apple", "banana", "apple", "orange", "banana"]

unique_data = []

# Remove duplicates
for item in data:
    if item not in unique_data:
        unique_data.append(item)

print("Unique Data:", unique_data)

# Validate before adding new data
new_item = input("Enter new item: ")

if new_item not in unique_data:
    unique_data.append(new_item)
    print("Item added successfully!")
else:
    print("Duplicate found! Not added.")

print("Final Data:", unique_data)