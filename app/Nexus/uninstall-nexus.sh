#!/usr/bin/env bash
#
# Nexus Uninstaller Script
#
# This script removes all Nexus system components that persist after deleting the app.
# Run with: sudo ./uninstall-nexus.sh [--keep-models]
#
# Options:
#   --keep-models   Preserve ~/.nexus/models when removing the Nexus data directory.
#
# Components removed:
# - LaunchDaemon: /Library/LaunchDaemons/com.zaydeindustries.nexus.networksetup.plist
# - Network script: /Library/Application Support/Nexus/
# - Log files: /var/log/com.zaydeindustries.nexus.networksetup.*
# - Network location: "nexus"
# - Nexus data directory: ~/.nexus (or all of ~/.nexus except models/ when --keep-models is set)
# - Launch at login registration
#

set -euo pipefail

KEEP_MODELS=0
for arg in "$@"; do
  case "$arg" in
  --keep-models)
    KEEP_MODELS=1
    ;;
  -h | --help)
    echo "Usage: sudo ./uninstall-nexus.sh [--keep-models]"
    echo "  --keep-models   Preserve ~/.nexus/models when removing the Nexus data directory."
    exit 0
    ;;
  *)
    echo "Unknown argument: $arg" >&2
    echo "Usage: sudo ./uninstall-nexus.sh [--keep-models]" >&2
    exit 2
    ;;
  esac
done

LABEL="com.zaydeindustries.nexus.networksetup"
# Current script path. Older installs used a different filename; keep the
# legacy path here so a fresh uninstall still cleans up upgraded machines.
CURRENT_SCRIPT_DEST="/Library/Application Support/Nexus/disable_bridge.sh"
LEGACY_SCRIPT_DEST="/Library/Application Support/Nexus/disable_bridge_enable_dhcp.sh"
PLIST_DEST="/Library/LaunchDaemons/com.zaydeindustries.nexus.networksetup.plist"
LOG_OUT="/var/log/${LABEL}.log"
LOG_ERR="/var/log/${LABEL}.err.log"
APP_BUNDLE_ID="com.zaydeindustries.nexus.Nexus"

# Resolve the invoking user's home, even when run via sudo.
USER_HOME="$(eval echo "~${SUDO_USER:-$USER}")"
NEXUS_DIR="$USER_HOME/.nexus"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo_info() {
  echo -e "${GREEN}[INFO]${NC} $1"
}

echo_warn() {
  echo -e "${YELLOW}[WARN]${NC} $1"
}

echo_error() {
  echo -e "${RED}[ERROR]${NC} $1"
}

# Check if running as root
if [[ $EUID -ne 0 ]]; then
  echo_error "This script must be run as root (use sudo)"
  exit 1
fi

echo ""
echo "========================================"
echo "        Nexus Uninstaller"
echo "========================================"
echo ""

# Unload the LaunchDaemon if running
echo_info "Stopping network setup daemon..."
if launchctl list | grep -q "$LABEL"; then
  launchctl bootout system/"$LABEL" 2>/dev/null || true
  echo_info "Daemon stopped"
else
  echo_warn "Daemon was not running"
fi

# Remove LaunchDaemon plist
if [[ -f $PLIST_DEST ]]; then
  rm -f "$PLIST_DEST"
  echo_info "Removed LaunchDaemon plist"
else
  echo_warn "LaunchDaemon plist not found (already removed?)"
fi

# Remove the script (current and legacy filenames) — backwards-compatible:
# tolerate either, both, or neither being present.
removed_any_script=0
for script in "$CURRENT_SCRIPT_DEST" "$LEGACY_SCRIPT_DEST"; do
  if [[ -f $script ]]; then
    rm -f "$script"
    echo_info "Removed network setup script: $script"
    removed_any_script=1
  fi
done
if [[ $removed_any_script -eq 0 ]]; then
  echo_warn "Network setup script not found (already removed?)"
fi

# Remove Nexus directory if empty
if [[ -d "/Library/Application Support/Nexus" ]]; then
  rmdir "/Library/Application Support/Nexus" 2>/dev/null &&
    echo_info "Removed Nexus support directory" ||
    echo_warn "Nexus support directory not empty, leaving in place"
fi

# Remove log files
if [[ -f $LOG_OUT ]] || [[ -f $LOG_ERR ]]; then
  rm -f "$LOG_OUT" "$LOG_ERR"
  echo_info "Removed log files"
else
  echo_warn "Log files not found (already removed?)"
fi

# Switch back to Automatic network location
echo_info "Restoring network configuration..."
if networksetup -listlocations | grep -q "^Automatic$"; then
  networksetup -switchtolocation Automatic 2>/dev/null || true
  echo_info "Switched to Automatic network location"
else
  echo_warn "Automatic network location not found"
fi

# Delete the nexus network location if it exists
if networksetup -listlocations | grep -q "^nexus$"; then
  networksetup -deletelocation nexus 2>/dev/null || true
  echo_info "Deleted 'nexus' network location"
else
  echo_warn "'nexus' network location not found (already removed?)"
fi

# Re-enable Thunderbolt Bridge if it exists
if networksetup -listnetworkservices 2>/dev/null | grep -q "Thunderbolt Bridge"; then
  networksetup -setnetworkserviceenabled "Thunderbolt Bridge" on 2>/dev/null || true
  echo_info "Re-enabled Thunderbolt Bridge"
fi

# Remove Nexus data directory (~/.nexus)
NEXUS_DIR_REMOVED=""
if [[ -d $NEXUS_DIR ]]; then
  if [[ $KEEP_MODELS == "1" && -d "$NEXUS_DIR/models" ]]; then
    find "$NEXUS_DIR" -mindepth 1 -maxdepth 1 ! -name models -exec rm -rf {} +
    NEXUS_DIR_REMOVED="kept_models"
    echo_info "Removed ~/.nexus (preserved models/)"
  else
    rm -rf "$NEXUS_DIR"
    NEXUS_DIR_REMOVED="full"
    echo_info "Removed ~/.nexus"
  fi
else
  echo_warn "~/.nexus not found (already removed?)"
fi

# Note about launch at login registration
# SMAppService-based login items cannot be removed from a shell script.
# They can only be unregistered from within the app itself or manually via System Settings.
echo_warn "Launch at login must be removed manually:"
echo_warn "  System Settings → General → Login Items → Remove Nexus"

# Check if Nexus.app exists in common locations
APP_FOUND=false
for app_path in "/Applications/Nexus.app" "$HOME/Applications/Nexus.app"; do
  if [[ -d $app_path ]]; then
    if [[ $APP_FOUND == false ]]; then
      echo ""
      APP_FOUND=true
    fi
    echo_warn "Nexus.app found at: $app_path"
    echo_warn "You may want to move it to Trash manually."
  fi
done

echo ""
echo "========================================"
echo_info "Nexus uninstall complete!"
echo "========================================"
echo ""
echo "The following have been removed:"
echo "  • Network setup LaunchDaemon"
echo "  • Network configuration script"
echo "  • Log files"
echo "  • 'nexus' network location"
case "$NEXUS_DIR_REMOVED" in
full) echo "  • Nexus data directory (~/.nexus)" ;;
kept_models) echo "  • Nexus data directory (~/.nexus, models preserved)" ;;
esac
echo ""
echo "Your network has been restored to use the 'Automatic' location."
echo "Thunderbolt Bridge has been re-enabled (if present)."
echo ""
echo "Manual step required:"
echo "  Remove Nexus from Login Items in System Settings → General → Login Items"
echo ""
