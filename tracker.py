import json

from confluent_kafka import Consumer

consumer_config = {
    "bootstrap.servers": "localhost:8081",
    "group.id": "event-tracker",
    "auto.offset.reset": "earliest"
}

consumer = Consumer(consumer_config)

consumer.subscribe(["accident-events"])

print("🟢 Consumer is running and subscribed to events topic")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print("❌ Error:", msg.error())
            continue

        value = msg.value().decode("utf-8")
        event = json.loads(value)
        print(f"📦 Received event: {event['event_type']} with severity {event['severity']}")
except KeyboardInterrupt:
    print("\n🔴 Stopping consumer")

finally:
    consumer.close()