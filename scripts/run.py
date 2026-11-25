import os
import subprocess
import webbrowser
import time
import threading
from pathlib import Path

USER_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = USER_DIR.parents[1]

LABEL_STUDIO_DATA_DIR = USER_DIR / "label_studio_data"
DOCS_DIR = PROJECT_ROOT / "docs"

HOST = "127.0.0.1"
PORT = "8080"


def stream_label_studio_output(process, ready_event):
    """
    Continuously print Label Studio output.

    When a known startup message is seen, signal that Label Studio is ready.
    """

    ready_phrases = [
        "Starting development server",
        "Quit the server with",
        "Label Studio is up",
        "Label Studio is running",
    ]

    if process.stdout is None:
        return

    for line in process.stdout:
        print(line, end="")

        if any(phrase in line for phrase in ready_phrases):
            ready_event.set()


def wait_for_label_studio(process, ready_event, timeout_seconds=90):
    """
    Wait until Label Studio appears to be ready based on its terminal output.

    This does not query the Label Studio URL or /health endpoint.
    """

    print("Waiting for Label Studio to start...")

    start_time = time.time()

    while time.time() - start_time < timeout_seconds:
        # If the process exited, fail early.
        if process.poll() is not None:
            raise RuntimeError(
                "Label Studio exited before it became ready. "
                "Check the terminal output above for errors."
            )

        if ready_event.is_set():
            print("Label Studio appears to be ready.")
            return

        time.sleep(0.25)

    raise TimeoutError(
        f"Timed out waiting for Label Studio to start after "
        f"{timeout_seconds} seconds."
    )


def main():
    if not LABEL_STUDIO_DATA_DIR.exists():
        raise RuntimeError(
            f"Label Studio data directory does not exist:\n"
            f"{LABEL_STUDIO_DATA_DIR}\n\n"
            "Ask the project coordinator to prepare your annotation project."
        )

    env = os.environ.copy()
    env["LABEL_STUDIO_BASE_DATA_DIR"] = str(LABEL_STUDIO_DATA_DIR)

    url = f"http://{HOST}:{PORT}"

    print("Starting Label Studio...")
    print(f"Using data directory: {LABEL_STUDIO_DATA_DIR}")
    print(f"URL: {url}")

    ready_event = threading.Event()

    process = subprocess.Popen(
        [
            "label-studio",
            "start",
            "--host",
            HOST,
            "--port",
            PORT,
        ],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )

    output_thread = threading.Thread(
        target=stream_label_studio_output,
        args=(process, ready_event),
        daemon=True,
    )
    output_thread.start()

    try:
        wait_for_label_studio(
            process,
            ready_event,
            timeout_seconds=5 * 60,
        )

        print(f"Opening browser: {url}")
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"Could not open browser automatically: {e}")
            print(f"Please open this URL manually: {url}")

        print()
        print("Label Studio is running.")
        print("Press Ctrl+C in this terminal to stop it.")

        process.wait()

    except KeyboardInterrupt:
        print("Stopping Label Studio...")
        process.terminate()

    finally:
        if process.poll() is None:
            process.terminate()


if __name__ == "__main__":
    main()
