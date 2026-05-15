# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

VPNFloatApp is a Windows floating window utility for managing VPN connections. It runs as a semi-transparent always-on-top tkinter window and interacts with Windows VPN interfaces via `rasdial` commands and PowerShell.

## Build & Run Commands

- **Run directly**: `python main.py` (requires admin privileges - app auto-escalates)
- **Build executable**: `pyinstaller VPNFloatApp.spec`
- **Output**: `dist/VPNFloatApp.exe`

## Architecture

```
main.py           - Entry point; checks admin rights, escalates if needed
float_window.py   - FloatWindow class: tkinter UI, drag handling, menu, status polling
vpn_manager.py    - VPN operations: list, connect, disconnect, toggle via rasdial/PowerShell
config.py         - JSON config persistence (window_position, selected_vpn, auto_start)
config.json       - Stored config (not committed)
admin.manifest    - UAC manifest for admin privilege requirement
VPNFloatApp.spec  - PyInstaller spec for building the .exe
```

## Key Implementation Details

- **Admin requirement**: App checks `IsUserAnAdmin()` and re-launches via `ShellExecuteW` with `runas` if not elevated
- **VPN detection**: Tries `rasdial`, then PowerShell `Get-VpnConnection`, then `System.Net.NetworkInformation.Network` interfaces
- **Status polling**: UI updates VPN status every 2 seconds via `root.after()`
- **Threading**: VPN connect/disconnect runs in a daemon thread to keep UI responsive
- **Auto-start**: Uses `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run` registry key
- **Encoding**: Uses `locale.getpreferredencoding()` (defaults to `gbk` on Chinese Windows) for subprocess output
