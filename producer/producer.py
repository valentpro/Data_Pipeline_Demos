import json
import time
import uuid
import random
from confluent_kafka import Producer

producer_config = {"bootstrap.servers": "kafka:9092"}

producer = Producer(producer_config)


def delivery_report(err, msg):
    if err:
        print(f"Sending failed: {err}")
    else:
        print(f"Sending successful {msg.value().decode('utf-8')}")
        print(f"Sending successful to {msg.topic()}")


def generate_event():
    return {
        "accident_anonymized_id": str(uuid.uuid4()),
        "lat": random.uniform(47.3, 55.1),
        "lon": random.uniform(5.9, 15.0),
        "event_type": {1:"frontal_collision", 2:"rear_end_collision", 3:"side_impact"}[random.randint(1, 3)],
        "delta_v": random.randint(1, 100),
        "speed_at_impact": random.randint(1, 200),
        "severity": random.randint(1, 5),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    }


if __name__ == "__main__":
    while True:
        evt = generate_event()
        value = json.dumps(evt).encode("utf-8")
        producer.produce(topic="accident_events", value=value, callback=delivery_report)
        producer.flush()
        print("Sent", evt)
        time.sleep(5)
