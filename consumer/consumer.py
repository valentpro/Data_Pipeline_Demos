import json
from confluent_kafka import Consumer


config = {
    'bootstrap.servers': 'kafka:9092',
    'group.id': 'logging-consumer',
    'auto.offset.reset': 'earliest',
}

consumer = Consumer(config)
consumer.subscribe(['accident_events'])

print("Consumer (logging) listening on topic 'accident_events'")

while True:
    msg = consumer.poll(timeout=1.0)
    if msg is None:
        continue
    if msg.error():
        print(f"Consumer error: {msg.error()}")
        continue
    
    value = json.loads(msg.value().decode('utf-8'))
    print("LOG:", value)
