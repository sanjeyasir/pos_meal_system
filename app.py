import flet as ft
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from ui.login_view import login_view
import asyncio
import os


# --- Global page reference ---
page = None
os.environ["FLET_FORCE_DESKTOP"] = "true"

# --- HTTP Server for fingerprint POST ---
class FingerprintHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        try:
            data = body
            print("Fingerprint POST received:", data)
        except Exception as e:
            print("Error parsing POST body:", e)
            data = {}

        # Send response
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')

        # Update Flet UI
        # In your POST handler
        if page and hasattr(page, "handle_fingerprint"):
            asyncio.run_coroutine_threadsafe(
                page.handle_fingerprint(data), 
                page.loop  # the Flet page event loop
            )

def run_server():
    server = HTTPServer(("0.0.0.0", 5000), FingerprintHandler)
    print("Fingerprint server running on port 5000...")
    server.serve_forever()

# --- Main Flet app ---
def main(p: ft.Page):
    global page
    page = p
    page.title = "Hayleys Eco Solutions"
    page.window_width = 1000
    page.window_height = 600
    page.window_icon = "diet.ico"

    # Start fingerprint server in background
    threading.Thread(target=run_server, daemon=True).start()

    # Show login view
    login_view(page)

ft.app(
    target=main,
    view=ft.AppView.FLET_APP,
    assets_dir="assets"
)



