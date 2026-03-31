import json
import time
import random
from datetime import datetime
import os

output_path = "data/stream_data"

# pastikan folder ada
os.makedirs(output_path, exist_ok=True)

locations = ["A", "B", "C", "D"]

while True:
    data = {
        "trip_id": random.randint(1000, 9999),
        "location": random.choice(locations),
        "fare": round(random.uniform(10, 100), 2),
        "timestamp": datetime.now().isoformat()
    }

    filename = f"{output_path}/trip_{int(time.time())}.json"

    with open(filename, "w") as f:
        json.dump(data, f)

    print("Generated:", data)
    time.sleep(2)
