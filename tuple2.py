
import datetime

# --- YOUR DATA GOES HERE ---
# Replace this 'my_data' list with your actual data.
# Each item should be a timestamp string.
my_data = [
    "2023-10-26 10:30:00",
    "2023-10-26 11:15:00",
    "2023-10-26 10:45:00",
    "2023-10-26 12:00:00",
    "2023-10-26 11:00:00",
    "2023-10-26 10:05:00",
    "2023-10-26 09:50:00",
    "2023-10-26 09:10:00",
    "2023-10-26 13:00:00",
    "2023-10-26 12:30:00",
    "2023-10-26 13:45:00",
    "2023-10-26 09:00:00",
    "2023-10-26 10:00:00",
    "2023-10-26 14:00:00",
    "2023-10-26 14:15:00",
    "2023-10-26 15:00:00",
]
# ---------------------------

# Initialize a dictionary to store counts for each hour
hour_counts = {}

# Process each timestamp in your data
for timestamp_str in my_data:
    try:
        # Convert the timestamp string to a datetime object
        # IMPORTANT: Ensure the format string matches your data's format!
        dt_object = datetime.datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        # print(dt_object)
        # Extract the hour (0-23)
        hour = dt_object.hour

        # Increment the count for this hour
        # If the hour is not yet a key in the dictionary, .get(hour, 0) returns 0,
        # so it effectively starts the count for that hour at 1.
        hour_counts[hour] = hour_counts.get(hour, 0) + 1
        print(hour_counts)
    except ValueError as e:
        print(f"Warning: Could not parse timestamp '{timestamp_str}'. Error: {e}")
        continue # Skip to the next timestamp if parsing fails

# Get the items from the dictionary as (hour, count) tuples
# Then, sort these tuples by the hour (the first element in each tuple)
sorted_counts_by_hour = sorted(hour_counts.items())

# Print the result
# print("Counts by hour (sorted as tuples):")
print(sorted_counts_by_hour)