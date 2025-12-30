SafeKeyCapture — Local, Consent-Driven Key Capture

Description
- SafeKeyCapture is a minimal, consent-first utility that captures keystrokes only while its GUI window is focused and the user explicitly consents. It's intended for educational demos and consented testing only.

Key files
- `safe_key_capture.py`: GUI application that records timestamped keys to a local log while the app is focused.
- `captured_keys.txt`: Append-only local log written next to the script when capture is active.
- `requirements.txt`: Runtime notes and optional dependencies for extra features.

Features
- Local-only capture (no network transmission).
- Explicit consent checkbox required before capture starts.
- Simple GUI showing recent keys and writing timestamps to `captured_keys.txt`.

Quickstart (Windows)
1. From the project folder run:

```powershell
python safe_key_capture.py
```

2. In the app: check the "I consent to local-only key capture" box and click **Start Capture**.
3. Make sure the app window is focused, type to generate events, then click **Stop Capture** when finished.

Verify output
- View the latest lines from the log:

```powershell
Get-Content .\captured_keys.txt -Tail 30
```

Notes on behavior
- The app only receives key events when it (or a widget inside it) is focused. It does not register global/background keystrokes.
- Keys are written as timestamped entries, for example: `2025-12-30 14:05:12 - a`.

Sanitizing or removing logs
- Delete the log files:

```powershell
Remove-Item .\captured_keys.txt -ErrorAction SilentlyContinue
Remove-Item .\keystrokes.txt -ErrorAction SilentlyContinue
```

- Or overwrite to clear content without deleting:

```powershell
Set-Content -Path .\captured_keys.txt -Value $null
Set-Content -Path .\keystrokes.txt -Value $null
```

Development notes
- Recommended Python: 3.8+
- `tkinter` is required (commonly included on Windows). If you add encrypted export or build features, see `requirements.txt` for optional packages like `cryptography` and `pyinstaller`.

Troubleshooting
- If the GUI doesn't appear, ensure you're running natively on Windows (not WSL without X11) and that a desktop session is active.
- To validate Tk availability run:

```powershell
python -c "import tkinter; print('tkinter OK')"
```

Responsible use
- Always obtain explicit consent before recording keystrokes. Do not use this project for covert monitoring, password harvesting, or any malicious activity.

Contributing
- This repository is an educational demo; submit improvements or issues via pull requests.

License
- No license specified. Use for demo/educational purposes only.
