# Run Polymind with Docker and ngrok

Start Docker Desktop and wait until its engine is running. Make sure `.env`
contains `OPENROUTER_API_KEY=your_key` (keep the real key private).

From PowerShell in this folder, build and start the app:

```powershell
docker compose up -d --build
```

Open http://localhost:8501 to check it. View logs with
`docker compose logs -f` (press Ctrl+C to stop viewing logs).

To share it, start ngrok in a separate PowerShell window:

```powershell
ngrok http 8501
```

Open the HTTPS forwarding URL shown by ngrok. If ngrok asks for an authtoken,
get it from your ngrok dashboard and run `ngrok config add-authtoken YOUR_TOKEN`
once. Keep the ngrok window open while sharing. Your computer, Docker Desktop,
and internet connection must remain on.

To turn the public link off, press Ctrl+C in the ngrok window. To stop the app:

```powershell
docker compose down
```

Run `docker compose up -d` to start it again; use `--build` after changing code.
The named Docker volume `polymind_data` keeps container conversations and
accounts across restarts. It starts with a fresh database; it does not import
the existing local `chat_app.db`. Do not use `docker compose down -v` if you
want to keep that data.

Anyone with the public link can reach the app and create an account, which can
consume your OpenRouter usage. Share it only with people you trust and protect
the endpoint with ngrok access controls before wider use.
