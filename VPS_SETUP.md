# VPS Setup Guide - Claude Code on DigitalOcean

Quick reference for connecting to and using Claude Code on the VPS.

## From Mac

### Connect via SSH
```bash
ssh vps
```

### Connect via VS Code
1. Press `Cmd+Shift+P`
2. Type: `Remote-SSH: Connect to Host`
3. Select: `root@159.203.139.119`
4. Open folder: `/root/YouTube_Meditation` (or wherever your project is)

### Run Claude Code
In VS Code terminal or SSH session:
```bash
su - claude
claude --dangerously-skip-permissions
```

## From iPhone

### Using Termius
1. Open Termius app
2. Connect to saved "VPS" connection
3. Attach to existing tmux session:
```bash
tmux attach -t work
```

Or start a new session:
```bash
tmux new -s work
```

### Run Claude Code from phone
```bash
su - claude
claude --dangerously-skip-permissions
```

## tmux Quick Reference

| Command | What it does |
|---------|-------------|
| `tmux new -s work` | Start new session called "work" |
| `tmux attach -t work` | Reconnect to session "work" |
| `tmux ls` | List all sessions |
| `Ctrl+B` then `D` | Detach from session (keeps running) |
| `Ctrl+B` then `[` | Scroll mode (q to exit) |

## VPS Details

- **IP**: 159.203.139.119
- **SSH Config**: Already set up as `vps` shortcut
- **User**: root (for SSH), then switch to `claude` user for Claude Code
- **Port Forwarding**: 8182 (for OAuth)

## First Time Setup (Already Done)

<details>
<summary>Click to see initial setup steps (for reference)</summary>

### SSH Config
Created `~/.ssh/config` on Mac:
```
Host vps
    HostName 159.203.139.119
    User root
    LocalForward 8182 localhost:8182
```

### VS Code Remote SSH
- Installed "Remote - SSH" extension by Microsoft
- Connected to `root@159.203.139.119`

### VPS Setup
- Ubuntu 24.04 LTS
- tmux, Node.js 22, Claude Code installed
- Created `claude` user for running Claude Code
- Tailscale installed (IP: 100.97.254.92)

</details>

---

**Most common workflow:**
1. `ssh vps` or connect via VS Code Remote SSH
2. `su - claude`
3. Run Claude Code with your Keyboard Maestro macro
