# Aufgabenstellung: Kafka-Datenpipeline mit Python, Docker, Flask und Leaflet

## Ziel
Baue ein Docker-basiertes System, das Unfallereignisse erzeugt, in Apache Kafka schreibt und auf einer Webkarte anzeigt.

## Anforderungen
- Docker Compose mit folgenden Services:
  - `kafka` (Confluent Kafka 7.x im KRaft-Modus)
  - `producer`
  - `consumer`
  - `dashboard`
- Python-Producer und -Consumer mit `confluent-kafka`
- Dashboard mit Flask
- Leaflet-Karte zur Anzeige der Daten

## Kafka
- `KAFKA_KRAFT_MODE=true`
- `KAFKA_PROCESS_ROLES=broker,controller`
- `KAFKA_CONTROLLER_QUORUM_VOTERS=1@kafka:9093`
- `KAFKA_LISTENERS=PLAINTEXT://0.0.0.0:9092,CONTROLLER://0.0.0.0:9093`
- `KAFKA_ADVERTISED_LISTENERS=PLAINTEXT://kafka:9092`
- Topic: `accident_events`

## Producer
- Erzeugt zufällige Events alle ~5 Sekunden
- Felder:
  - `accident_anonymized_id`
  - `lat`, `lon`
  - `event_type`
  - `delta_v`
  - `speed_at_impact`
  - `severity`
  - `timestamp`
- Koordinatenbereich: Deutschland
  - `lat`: `47.3–55.1`
  - `lon`: `5.9–15.0`

## Consumer
- Liest vom Topic `accident_events`
- Gibt empfangene Events in der Konsole aus

## Dashboard
- Flask-App auf Port `5000`
- Endpunkte:
  - `/` → HTML-Seite mit Leaflet-Karte
  - `/data` → JSON mit aktuellen Ereignissen
- Konsumiert ebenfalls `accident_events`
- Zeigt Marker auf der Karte
- Popup zeigt alle Attribute des Ereignisses

## Bewertungskriterien
- Funktionierendes Docker-Setup
- Konsistente Topic-Nutzung
- Korrekte KRaft-Konfiguration
- Einheitliche Verwendung von `confluent-kafka`
- Geo-Daten in Deutschland
- Karte mit vollständigen Popups

## Start
```bash
docker-compose up -d --build
```