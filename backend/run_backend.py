"""
Standalone entrypoint for PyInstaller-bundled ClearSight Docs backend.
Invoked by Electron main process as:
    backend --port <port> --host 127.0.0.1
"""
import argparse
import uvicorn
from api import app


def main() -> None:
    parser = argparse.ArgumentParser(description="ClearSight Docs Backend Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
