

# Ask the user for input values
average_speed = float(input("Enter your average speed (mph): "))
speed_limit = float(input("Enter the speed limit (mph): "))
distance = float(input("Enter the distance traveled (miles): "))

# Calculate travel times
time_at_limit = distance / speed_limit
time_at_average = distance / average_speed

# Calculate time saved in minutes
time_saved_minutes = (time_at_limit - time_at_average) * 60

# Display result
print(f"Time saved: {time_saved_minutes:.2f} minutes")
