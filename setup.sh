#!/usr/bin/env bash
# ==============================================================================
# Development Environment Setup Script
# Opens Firefox with Code & Debug DSA Python Course and launches Antigravity IDE
# Fully compatible with both Bash and Zsh
# ==============================================================================

# Ensure ~/.local/bin and snap binaries are in PATH
export PATH="$HOME/.local/bin:/snap/bin:$PATH"

PROJECT_DIR="/home/hammad/project/dsa"
PLAYLIST_URL="https://youtube.com/playlist?list=PLhR2IpV1b2FwWwviBHRrR118YAaSlyhTU&si=q0sPCdlg3LjogugN"

echo "=== Initializing DSA Study & Dev Environment ==="
echo "Working from: $(pwd)"
echo "Project Path: $PROJECT_DIR"

# 1. Open Firefox with the DSA Playlist
echo "[1/2] Opening Firefox with Code & Debug DSA Python Course..."
if command -v firefox >/dev/null 2>&1; then
    nohup firefox "$PLAYLIST_URL" >/dev/null 2>&1 &
else
    echo "Firefox command not found in PATH, trying xdg-open..."
    nohup xdg-open "$PLAYLIST_URL" >/dev/null 2>&1 &
fi

sleep 1

# 2. Open Working Antigravity IDE (Snap version)
echo "[2/2] Opening Antigravity IDE application..."
SNAP_ANTIGRAVITY="/snap/bin/antigravity-ide-snap.antigravity-ide"
if [ -x "$SNAP_ANTIGRAVITY" ]; then
    env -u ELECTRON_RUN_AS_NODE nohup "$SNAP_ANTIGRAVITY" "$PROJECT_DIR" >/dev/null 2>&1 &
elif command -v antigravity-ide >/dev/null 2>&1; then
    env -u ELECTRON_RUN_AS_NODE nohup antigravity-ide "$PROJECT_DIR" >/dev/null 2>&1 &
else
    echo "Error: Could not locate Antigravity IDE executable." >&2
fi

# 3. If sourced in interactive zsh or bash, activate the virtual environment
if [ -f "$PROJECT_DIR/.venv/bin/activate" ]; then
    if [ -n "$ZSH_VERSION" ]; then
        source "$PROJECT_DIR/.venv/bin/activate" 2>/dev/null
    elif [ -n "$BASH_VERSION" ] && [ "${BASH_SOURCE[0]}" != "$0" ]; then
        source "$PROJECT_DIR/.venv/bin/activate" 2>/dev/null
    fi
fi

echo "Environment setup triggered successfully! Happy coding!"
