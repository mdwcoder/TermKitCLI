#!/bin/bash
set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== TermKitCLI Installer ===${NC}"

# 1. Verify Environment
echo -e "${YELLOW}[*] Checking environment...${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] Python 3 is not installed.${NC}"
    exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
PY_MAJOR=$(echo "$PY_VERSION" | cut -d. -f1)
PY_MINOR=$(echo "$PY_VERSION" | cut -d. -f2)

if [ "$PY_MAJOR" -lt 3 ] || ([ "$PY_MAJOR" -eq 3 ] && [ "$PY_MINOR" -lt 10 ]); then
    echo -e "${RED}[ERROR] Python 3.10+ is required. Found $PY_VERSION.${NC}"
    exit 1
fi

echo -e "${GREEN}[OK] Python $PY_VERSION detected.${NC}"

# Check for pip
if ! python3 -m pip --version &> /dev/null; then
    echo -e "${RED}[ERROR] pip is not available.${NC}"
    exit 1
fi

# 2. Installation Strategy
INSTALL_DIR="$(pwd)"

if command -v pipx &> /dev/null; then
    echo -e "${YELLOW}[*] pipx detected. Installing safely with pipx...${NC}"
    
    # Check if already installed
    if pipx list | grep -q "termkitcli"; then
        echo -e "${YELLOW}[!] TermKitCLI is already installed in pipx.${NC}"
        echo -e "    Reinstalling to ensure latest version..."
        pipx install . --force
    else
        pipx install .
    fi
    
    echo -e "${GREEN}[SUCCESS] Installed via pipx.${NC}"
    echo -e "You can now run: ${GREEN}termkitcli --help${NC}"

else
    echo -e "${YELLOW}[*] pipx NOT found. Installing in local .venv...${NC}"
    
    VENV_DIR="$INSTALL_DIR/.venv"
    
    if [ -d "$VENV_DIR" ]; then
        echo -e "${YELLOW}[!] Existing .venv found. Re-using it.${NC}"
    else
        echo -e "    Creating virtual environment at $VENV_DIR..."
        python3 -m venv "$VENV_DIR"
    fi
    
    # Install
    source "$VENV_DIR/bin/activate"
    echo -e "    Installing dependencies..."
    pip install .
    
    BIN_PATH="$VENV_DIR/bin/termkitcli"
    
    echo -e "${GREEN}[SUCCESS] Installed in local .venv.${NC}"
    echo -e "\nTo run TermKitCLI, use one of the following:"
    echo -e "  1. Activate venv:   ${GREEN}source $VENV_DIR/bin/activate && termkitcli${NC}"
    echo -e "  2. Direct execute:  ${GREEN}$BIN_PATH${NC}"
    echo -e "  3. Create alias:    ${GREEN}echo 'alias termkitcli=\"$BIN_PATH\"' >> ~/.bashrc${NC}"
fi

echo -e "\n${GREEN}=== Installation Complete ===${NC}"
echo -e "To uninstall, simply delete this directory or run 'pipx uninstall termkitcli' if used."
