def evaluate_store(crowd_count):

    if crowd_count < 15:
        return "Low Traffic"

    elif crowd_count < 35:
        return "Moderate Traffic"

    else:
        return "High Congestion"

counts = [8, 18, 42]

for count in counts:

    status = evaluate_store(count)

    print(f"Crowd Count: {count} -> {status}")