"""Start the reference API. Used by Docker because the folder name is not a valid module path."""

import sys
from pathlib import Path

import uvicorn

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from app import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
