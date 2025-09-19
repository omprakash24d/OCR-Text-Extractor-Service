# OCR Text Extractor Service

A lightweight, background OCR text extractor for Ubuntu (Wayland/GNOME) with a keyboard shortcut.

## Features
- Drag-and-select screenshot for text extraction
- Copies text directly to clipboard
- Runs as a background service for instant OCR
- Auto-starts at login
- Works entirely with free, open-source tools (easyocr, pyperclip, gnome-screenshot)

## Installation
1. Set up virtual environment and Python dependencies:
   ```bash
   python3 -m venv ~/.venvs/ocr
   source ~/.venvs/ocr/bin/activate
   pip install --upgrade pip
   pip install easyocr pyperclip pillow torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
   deactivate
   ```

2. Place `text-extractor-service.py` and `text-extractor-trigger.py` in `~/.local/bin/`  
   (or adjust paths in the scripts)

3. Set up systemd user service for auto-start:
   ```bash
   mkdir -p ~/.config/systemd/user
   # copy service file here (adjust ExecStart path)
   systemctl --user daemon-reload
   systemctl --user enable text-extractor.service
   systemctl --user start text-extractor.service
   ```

4. Assign keyboard shortcut to `text-extractor-trigger.py` for instant OCR

## Notes
- OCR engine loads once in the background for fast repeated captures
- Temporary screenshots stored in /tmp
