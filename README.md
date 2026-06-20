# Ink Marker Production Line – Advanced Programming Project

This project simulates a manufacturing production line for an ink marker. It includes:

- Website with dashboard pages
- Product and production line concept
- Frontend HMI with start, stop, reset and fault simulation
- Python backend logic using FastAPI
- InfluxDB database connection
- Grafana dashboard provisioning
- Quality control module
- Conclusion and evaluation section

## Product components

1. Marker body
2. Ink container
3. Writing tip
4. Cap

## How to open the website locally

Open `index.html` in your browser.

## How to run backend + InfluxDB + Grafana

Install Docker Desktop, then run:

```bash
docker compose up --build
```

Open:

- Website: open `index.html`
- Backend API: http://localhost:8000
- InfluxDB: http://localhost:8086
- Grafana: http://localhost:3000

Grafana login:

- Username: admin
- Password: admin

## How to create data

After Docker is running, open these backend endpoints:

- POST `/start`
- POST `/cycle`
- POST `/stop`
- POST `/reset`

You can test them in Swagger at:

http://localhost:8000/docs

## GitHub Pages

Upload all files to a GitHub repository named:

`ink-marker-production-line`

Then go to Settings → Pages → Deploy from branch → main → root.
