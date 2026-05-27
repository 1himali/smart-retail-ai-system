import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sample_data.csv")

print(data)

average_count = data["people_count"].mean()

max_count = data["people_count"].max()

print(f"Average Count: {average_count}")
print(f"Maximum Count: {max_count}")

plt.plot(data["timestamp"], data["people_count"])

plt.xlabel("Time")
plt.ylabel("People Count")
plt.title("Store Crowd Analysis")

plt.savefig("crowd_analysis.png")

plt.show()
