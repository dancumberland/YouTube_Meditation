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

### First Time iPhone Setup

**Step 1: Get your SSH private key**

On your Mac Terminal, run:
```bash
cat ~/.ssh/id_ed25519
```

Take a screenshot or copy the entire output (starts with `-----BEGIN OPENSSH PRIVATE KEY-----`).

**Step 2: Add key to Termius**
1. Open **Termius** on iPhone
2. Tap **Keychain** (bottom menu)
3. Tap **+** (top right)
4. Tap **Key**
5. Name it "VPS Key"
6. Paste the private key
7. Tap **Save**

**Step 3: Create VPS connection**
1. Tap **Hosts** (bottom menu)
2. Tap **+** (top right)
3. Fill in:
   - **Alias**: VPS Claude Code
   - **Hostname**: `159.203.139.119`
   - **Username**: `root`
   - **Key**: Select "VPS Key"
4. Tap **Save**

### Daily Use from iPhone

**Connect to VPS:**
1. Open Termius
2. Tap your "VPS Claude Code" host

**Navigate to project:**
```bash
cd YouTube_Meditation
```

**Start tmux session:**
```bash
tmux new -s work
```

Or attach to existing session:
```bash
tmux attach -t work
```

**Switch to claude user and navigate:**
```bash
su - claude
cd /root/YouTube_Meditation
```

**Run Claude Code:**
```bash
claude --dangerously-skip-permissions
```

Or use your Keyboard Maestro macro.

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
- **GitHub SSH**: Already configured - can push/pull from VPS

## Git Push/Pull from VPS

GitHub authentication is set up via SSH, so you can push and pull from anywhere:

```bash
# In your project directory
git add .
git commit -m "Your commit message"
git push
```

Works from Mac SSH, VS Code, or iPhone Termius - no passwords needed.

## YouTube Meditation Project

### Project Structure

The YouTube_Meditation project has integrated systems from The Meaning Movement:

```
YouTube_Meditation/
├── Operations/
│   ├── ImageGeneration/      # Ideogram API for cover images
│   ├── VoiceEnrichment/       # Voice patterns & content quality
│   └── CompetitorAnalysis/    # YouTube competitor research
├── ClientData/BrandVoice/     # Voice reference (adapt for meditation)
├── Pipeline/                  # Content production workflow
├── tools/                     # CLI utilities
├── scripts/                   # Meditation scripts by theme
├── audio/                     # Generated audio files
├── video/                     # Generated videos
├── cover_images/              # Generated cover images
├── research/                  # Market research & gaps
└── src/                       # Source code
```

### Python Environment

**Activate virtual environment:**
```bash
cd ~/YouTube_Meditation
source venv/bin/activate
```

**Installed packages:**
- `elevenlabs` - Voice synthesis
- `yt-dlp` - YouTube video download
- `pandas`, `numpy` - Data analysis
- `beautifulsoup4` - Web scraping
- `python-dotenv` - Environment variables

### API Keys

Copy `.env.example` to `.env` and add your keys:

```bash
cp .env.example .env
nano .env
```

Required:
- `IDEOGRAM_API_KEY` - Image generation
- `ELEVEN_LABS_API_KEY` - Voice synthesis
- `YOUTUBE_API_KEY` - Video uploads
- `DATAFORSEO_LOGIN` / `DATAFORSEO_PASSWORD` - Competitor research (optional)

### Documentation

- `PROJECT_REQUIREMENTS.md` - Full project requirements & info gaps
- `INTEGRATION_GUIDE.md` - How to use integrated systems
- See individual `README.md` files in each Operations/ folder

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

### GitHub SSH Authentication
On VPS:
```bash
# Generate SSH key for GitHub
ssh-keygen -t ed25519 -C "dc@dancumberlandlabs.com" -f ~/.ssh/github_key -N ""

# Show public key
cat ~/.ssh/github_key.pub
```

Copy the public key and add to GitHub:
1. Go to https://github.com/settings/keys
2. Click "New SSH key"
3. Title: "VPS Claude Code"
4. Paste the public key
5. Click "Add SSH key"

Configure VPS:
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/github_key
cd ~/YouTube_Meditation
git remote set-url origin git@github.com:dancumberland/YouTube_Meditation.git
```

### Claude Code Configuration
All global Claude configs copied to VPS:
- Global CLAUDE.md (`~/.claude/CLAUDE.md`)
- Commands (`~/.claude/commands/`)
- Skills (`~/.claude/skills/`)
- Project template (`~/AI_Tools/00_Claude_Code_Template`)

</details>

---

**Most common workflow:**
1. `ssh vps` or connect via VS Code Remote SSH
2. `su - claude`
3. Run Claude Code with your Keyboard Maestro macro
