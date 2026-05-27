import datetime

incident = {
    "timestamp": str(datetime.datetime.now()),
    "event": "High Congestion",
    "severity": "High"
}

with open("incident_log.txt", "a") as file:
    file.write(str(incident) + "\n")

print("Incident logged.")