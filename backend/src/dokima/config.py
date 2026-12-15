"""Runtime configuration for the Dokima API."""

from pathlib import Path

from dotenv import load_dotenv

# Load backend/.env regardless of the current working directory.
_ = load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# The Vite dev server is on a different origin, so the browser needs CORS.
ALLOWED_ORIGINS = ["http://localhost:5173", "http://127.0.0.1:5173"]
