# Personal AI Memory Engine

This is a FastAPI-based Personal AI Memory application that uses FAISS for long-term vector storage, PostgreSQL for short-term memory flags, and OpenAI/OpenRouter models.

## Deployment with Docker

The application is completely dockerized. To deploy it as a complete product:

### 1. Configure Environment

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit the `.env` file and insert your `OPENROUTER_API_KEY`. (The `DATABASE_URL` is already configured for the Docker setup).

### 2. Build and Run

Make sure you have Docker and Docker Compose installed. Then simply run:

```bash
docker-compose up -d --build
```

### 3. Verify Deployment

The API will be available at: `http://localhost:8000`

You can test the endpoints:
- Check server status: `GET http://localhost:8000/`
- Check API docs (Swagger): `GET http://localhost:8000/docs`
- Add a memory: `POST http://localhost:8000/add` (JSON body: `{"text": "your memory here"}`)
- Search memory: `GET http://localhost:8000/search?query=...`
- Ask the AI: `GET http://localhost:8000/ask?query=...`

## Stopping the Application

To shut down the app:

```bash
docker-compose down
```

Note: The database volumes are persisted via a named volume, meaning your memories will remain if you restart the container.
