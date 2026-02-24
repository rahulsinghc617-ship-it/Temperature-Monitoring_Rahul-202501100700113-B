import random
import time

min_limit = float(input("Enter Minimum Temperature Limit: "))
max_limit = float(input("Enter Maximum Temperature Limit: "))

print("\nTemperature Monitoring Started...\n")

while True:
    temperature = random.uniform(0, 100)
    print(f"Current Temperature: {temperature:.2f}°C")

    if temperature > max_limit:
        print("Alert: Temperature is too high")
    elif temperature < min_limit:
        print("Alert: Temperature is too low")
    else:
        print("Temperature is within acceptable limit")

    print("-----------------------------------")
    time.sleep(2)