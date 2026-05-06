from confluent_kafka import Consumer
import json
import threading
from flask import Flask, jsonify, render_template

app = Flask(__name__, template_folder='templates')

accidents = []

def consume():
    config = {
        'bootstrap.servers': 'kafka:9092',
        'group.id': 'dashboard-group',
        'auto.offset.reset': 'earliest',
    }
    consumer = Consumer(config)
    consumer.subscribe(['accident_events'])

    while True:
        msg = consumer.poll(timeout=1.0)
        if msg is None:
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue
        
        value = json.loads(msg.value().decode('utf-8'))
        accidents.append(value)


@app.route("/data")
def data():
    return jsonify(accidents)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    t = threading.Thread(target=consume, daemon=True)
    t.start()
    app.run(host="0.0.0.0", port=5000)
