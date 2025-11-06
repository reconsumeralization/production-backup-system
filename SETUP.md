# Setup Guide

Complete setup instructions for the Production Backup System.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Testing](#testing)
- [Automation](#automation)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements

- **Python**: 3.7 or higher
- **Operating System**: Windows, Linux, or macOS
- **Disk Space**: Sufficient space for backups (at least 2x source size recommended)
- **Git** (optional): For git backup features

### Check Python Version

```bash
python --version
# or
python3 --version
```

Should output `Python 3.7.0` or higher.

## Installation

### Method 1: Clone from GitHub

```bash
# Clone the repository
git clone https://github.com/yourusername/production-backup-system.git
cd production-backup-system

# Verify files
ls -la
```

### Method 2: Download ZIP

1. Download from GitHub: `Code > Download ZIP`
2. Extract to desired location
3. Navigate to directory

### Verify Installation

```bash
# Check that main script is executable
python backup.py --help

# Check health check script
python health_check.py --help
```

Expected output: Help text with available options.

## Configuration

### Option 1: Environment Variables (Recommended)

Create a `.env` file or set system environment variables:

**Linux/macOS** (`.bashrc` or `.zshrc`):
```bash
export BACKUP_SOURCE_DIR="/home/user/projects"
export BACKUP_DEST_DIR="/mnt/backup/projects"
export BACKUP_KEEP_DAYS=30
export BACKUP_ENABLE_GIT=true
```

**Windows** (PowerShell):
```powershell
[System.Environment]::SetEnvironmentVariable('BACKUP_SOURCE_DIR', 'C:\Users\YourName\Projects', 'User')
[System.Environment]::SetEnvironmentVariable('BACKUP_DEST_DIR', 'D:\Backups\Projects', 'User')
[System.Environment]::SetEnvironmentVariable('BACKUP_KEEP_DAYS', '30', 'User')
[System.Environment]::SetEnvironmentVariable('BACKUP_ENABLE_GIT', 'true', 'User')
```

**Windows** (Command Prompt):
```cmd
setx BACKUP_SOURCE_DIR "C:\Users\YourName\Projects"
setx BACKUP_DEST_DIR "D:\Backups\Projects"
setx BACKUP_KEEP_DAYS "30"
setx BACKUP_ENABLE_GIT "true"
```

### Option 2: Configuration File

Create `config.json`:

```json
{
  "source_dir": "/path/to/your/project",
  "backup_dir": "/path/to/backup/destination",
  "keep_days": 30,
  "enable_git": true,
  "file_patterns": [
    "*.py",
    "*.js",
    "*.ts",
    "*.tsx",
    "*.jsx",
    "*.md",
    "*.json",
    "*.yaml",
    "*.yml",
    "*.html",
    "*.css",
    "*.scss",
    "README*",
    "requirements.txt",
    "package.json",
    "Dockerfile",
    "docker-compose.yml",
    "*.sh",
    "*.bat"
  ],
  "exclude_dirs": [
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".git",
    ".next",
    "dist",
    "build",
    "target",
    ".pytest_cache",
    ".mypy_cache",
    "coverage"
  ],
  "exclude_extensions": [
    ".mp4",
    ".mov",
    ".avi",
    ".zip",
    ".tar.gz",
    ".tar",
    ".7z",
    ".rar",
    ".iso",
    ".dmg",
    ".exe",
    ".dll"
  ]
}
```

Save as `config.json` in the same directory as `backup.py`.

### Option 3: Command-Line Arguments

```bash
python backup.py \
  --source /path/to/source \
  --dest /path/to/backups \
  --config config.json
```

### Configuration Priority

Settings are applied in this order (later overrides earlier):

1. Default values (in code)
2. Configuration file (`config.json`)
3. Environment variables
4. Command-line arguments

## Testing

### Test Basic Functionality

```bash
# Create test directory
mkdir -p /tmp/test-backup-source
echo "test file" > /tmp/test-backup-source/test.txt

# Run test backup
python backup.py \
  --source /tmp/test-backup-source \
  --dest /tmp/test-backup-dest

# Verify backup was created
ls -la /tmp/test-backup-dest/

# Check health
python health_check.py --backup-dir /tmp/test-backup-dest
```

### Test Incremental Backup

```bash
# Modify a file
echo "updated content" >> /tmp/test-backup-source/test.txt

# Run incremental backup
python backup.py \
  --source /tmp/test-backup-source \
  --dest /tmp/test-backup-dest

# Should show 1 changed file
```

### Test Full Backup

```bash
python backup.py \
  --source /tmp/test-backup-source \
  --dest /tmp/test-backup-dest \
  --weekly
```

### Test Recovery

```bash
# Delete source file
rm /tmp/test-backup-source/test.txt

# Restore from backup
cp /tmp/test-backup-dest/incremental_*/test.txt /tmp/test-backup-source/

# Verify
cat /tmp/test-backup-source/test.txt
```

## Automation

### Linux/macOS - Cron

Edit crontab:
```bash
crontab -e
```

Add entries:
```cron
# Daily incremental backup at 2 AM
0 2 * * * cd /path/to/production-backup-system && python backup.py

# Weekly full backup on Sunday at 3 AM
0 3 * * 0 cd /path/to/production-backup-system && python backup.py --weekly

# Daily health check at 9 AM
0 9 * * * cd /path/to/production-backup-system && python health_check.py
```

### Windows - Task Scheduler

**Create Daily Backup Task:**

1. Open Task Scheduler
2. Create Basic Task
3. Name: "Daily Backup"
4. Trigger: Daily at 2:00 AM
5. Action: Start a program
   - Program: `python`
   - Arguments: `C:\path\to\backup.py`
   - Start in: `C:\path\to\production-backup-system`

**Create Weekly Backup Task:**

1. Create Basic Task
2. Name: "Weekly Full Backup"
3. Trigger: Weekly on Sunday at 3:00 AM
4. Action: Start a program
   - Program: `python`
   - Arguments: `C:\path\to\backup.py --weekly`
   - Start in: `C:\path\to\production-backup-system`

**PowerShell Script for Task Creation:**

```powershell
# Daily backup
$action = New-ScheduledTaskAction -Execute "python" -Argument "C:\path\to\backup.py" -WorkingDirectory "C:\path\to\production-backup-system"
$trigger = New-ScheduledTaskTrigger -Daily -At 2am
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName "DailyBackup" -Description "Daily incremental backup"

# Weekly backup
$action = New-ScheduledTaskAction -Execute "python" -Argument "C:\path\to\backup.py --weekly" -WorkingDirectory "C:\path\to\production-backup-system"
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 3am
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName "WeeklyBackup" -Description "Weekly full backup"
```

### Docker

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backup.py health_check.py config.json ./

# Set default environment variables
ENV BACKUP_SOURCE_DIR=/data
ENV BACKUP_DEST_DIR=/backups
ENV BACKUP_KEEP_DAYS=30

VOLUME ["/data", "/backups"]

CMD ["python", "backup.py"]
```

Build and run:

```bash
# Build image
docker build -t production-backup-system .

# Run daily backup
docker run -v /path/to/source:/data -v /path/to/backups:/backups production-backup-system

# Run weekly backup
docker run -v /path/to/source:/data -v /path/to/backups:/backups production-backup-system python backup.py --weekly
```

### systemd (Linux)

Create `/etc/systemd/system/backup.service`:

```ini
[Unit]
Description=Production Backup Service
After=network.target

[Service]
Type=oneshot
User=backup
Group=backup
WorkingDirectory=/opt/production-backup-system
ExecStart=/usr/bin/python3 /opt/production-backup-system/backup.py
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

Create `/etc/systemd/system/backup.timer`:

```ini
[Unit]
Description=Daily Backup Timer
Requires=backup.service

[Timer]
OnCalendar=daily
OnCalendar=02:00
Persistent=true

[Install]
WantedBy=timers.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable backup.timer
sudo systemctl start backup.timer
sudo systemctl status backup.timer
```

## Git Integration

### Setup Git Remote

If you want to use git backup features:

```bash
cd /path/to/your/project

# Initialize git (if not already)
git init

# Add remote
git remote add origin https://github.com/yourusername/your-repo.git

# Or use SSH
git remote add origin git@github.com:yourusername/your-repo.git

# Configure git
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Test connection
git remote -v
```

### Disable Git Backup

If you don't want git integration:

```bash
export BACKUP_ENABLE_GIT=false
```

Or in `config.json`:
```json
{
  "enable_git": false
}
```

## Troubleshooting

### Issue: "Permission Denied"

**Cause**: Insufficient permissions to read source or write backup

**Solution**:
```bash
# Check permissions
ls -la /path/to/source
ls -la /path/to/backups

# Fix permissions (Linux/macOS)
chmod -R u+rw /path/to/source
chmod -R u+rw /path/to/backups

# Windows: Right-click > Properties > Security > Edit
```

### Issue: "No module named 'pathlib'"

**Cause**: Python version too old

**Solution**:
```bash
# Upgrade Python
python --version  # Check current version
# Install Python 3.7+ from python.org
```

### Issue: "Backup directory not found"

**Cause**: Parent directory doesn't exist

**Solution**:
```bash
# Create parent directory
mkdir -p /path/to/backups

# Or let the system create it (it will try automatically)
```

### Issue: "Git push failed"

**Cause**: Git remote not configured or authentication required

**Solution**:
```bash
# Check git remote
git remote -v

# Add remote if missing
git remote add origin <your-repo-url>

# Configure credentials (HTTPS)
git config credential.helper store

# Or use SSH keys (recommended)
ssh-keygen -t ed25519 -C "your.email@example.com"
cat ~/.ssh/id_ed25519.pub  # Add to GitHub
```

### Issue: "Backup is too slow"

**Cause**: Too many files or large files

**Solution**:

1. **Exclude more directories**:
   ```json
   {
     "exclude_dirs": ["node_modules", "dist", "build", ".venv", "videos"]
   }
   ```

2. **Exclude large file types**:
   ```json
   {
     "exclude_extensions": [".mp4", ".zip", ".tar.gz"]
   }
   ```

3. **Use incremental backups** (default) instead of full backups

### Issue: "Out of disk space"

**Cause**: Too many old backups

**Solution**:

1. **Reduce retention period**:
   ```bash
   export BACKUP_KEEP_DAYS=7
   ```

2. **Manually cleanup**:
   ```bash
   python backup.py  # Will auto-cleanup old backups
   ```

3. **Increase backup storage**

### Enable Debug Logging

Modify `backup.py` to add logging:

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='backup.log'
)
```

## Next Steps

1. **Run first backup**: `python backup.py`
2. **Verify backup**: `python health_check.py`
3. **Set up automation**: Choose cron, Task Scheduler, or Docker
4. **Test recovery**: Practice restoring files
5. **Monitor**: Check health dashboard regularly

## Support

- **Documentation**: [README.md](README.md)
- **Security**: [SECURITY.md](SECURITY.md)
- **Issues**: [GitHub Issues](https://github.com/yourusername/production-backup-system/issues)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

---

**Setup complete! Your backups are now protected.**
