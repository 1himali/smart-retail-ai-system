import random
import time

while True:

    people_count = random.randint(5, 50)

    print(f"Current Crowd Count: {people_count}")

    if people_count > 35:
        print("ALERT: High congestion detected!")

    time.sleep(5)