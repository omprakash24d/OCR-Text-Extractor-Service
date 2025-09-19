#!/home/thirdsem/.venvs/ocr/bin/python3
import os, subprocess, tempfile, pyperclip, easyocr, socket

SOCKET_PATH = "/tmp/text-extractor.sock"

def capture_area(reader):
    tmpfile = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    tmpfile.close()
    subprocess.run(["gnome-screenshot", "--area", "-f", tmpfile.name])
    result = reader.readtext(tmpfile.name, detail=0)
    text = "\n".join(result)
    pyperclip.copy(text)
    print("✅ Text copied to clipboard.")

def run_server():
    if os.path.exists(SOCKET_PATH):
        os.remove(SOCKET_PATH)
    reader = easyocr.Reader(['en'], gpu=False)
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    sock.bind(SOCKET_PATH)
    sock.listen(1)
    print("🚀 Text Extractor Service running...")
    while True:
        conn, _ = sock.accept()
        data = conn.recv(1024)
        if data == b"capture":
            capture_area(reader)
        conn.close()

if __name__ == "__main__":
    run_server()
