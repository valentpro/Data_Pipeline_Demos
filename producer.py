import json
import uuid

from confluent_kafka import Producer

producer_config = {"bootstrap.servers": "localhost:8081"}

producer = Producer(producer_config)


def delivery_report(err, msg):
    if err:
        print(f"Sending failed: {err}")
    else:
        print(f"Sending successful {msg.value().decode('utf-8')}")
        print(
            f"Sending successful to {msg.topic()}"
        )  # : partition {msg.partition()} : at offset {msg.offset()}")


event = {
    "vehicle_anonymized_id": str(uuid.uuid4()),
    "event_type": "frontal_collision",
    "severity": 4,
    "delta_v": 50,
    "speed_at_impact": 80,
    "timestamp": "2024-06-01T12:00:00Z",
    "position": {"latitude": 37.7749, "longitude": -122.4194},
}

value = json.dumps(event).encode("utf-8")

producer.produce(topic="accident_events", value=value, callback=delivery_report)

producer.flush()
