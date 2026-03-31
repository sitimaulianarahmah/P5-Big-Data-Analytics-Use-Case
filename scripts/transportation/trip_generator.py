import json
import time
import random
from datetime import datetime
import os

output_path = "stream_data/transportation"
os.makedirs(output_path, exist_ok=True)

locations = ["Jakarta", "Bandung", "Surabaya", "Medan"]
vehicles = ["car", "motor", "taxi"]

while True:
    data = {
        "trip_id": random.randint(1000, 9999),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "location": random.choice(locations),
        "vehicle": random.choice(vehicles),
        "distance": round(random.uniform(1, 20), 2),
        "fare": random.randint(10000, 100000)
    }

    filename = f"{output_path}/trip_{int(time.time())}.json"

    with open(filename, "w") as f:
        json.dump(data, f)

    print("Generated:", data)
    time.sleep(3)