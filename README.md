# Production Backup System

**Enterprise-grade backup solution with security hardening**

A robust, security-focused backup system designed for production environments. Features path traversal protection, configurable paths, incremental and full backups, and comprehensive error handling.

## Key Features

### Security Hardening

- **Path Traversal Protection**: Validates all file paths to prevent directory traversal attacks
- **Command Injection Prevention**: Uses `shell=False` in all subprocess calls
- **Input Sanitization**: Validates and sanitizes all user inputs
- **Safe File Operations**: Comprehensive error handling and validation

### Backup Capabilities

- **Incremental Backups**: Only backup changed files (daily)
- **Full Backups**: Complete backup of all files (weekly)
- **SHA-256 Checksums**: File integrity verification
- **Manifest Generation**: Detailed backup metadata
- **Git Integration**: Automatic commit and push support
- **Automatic Cleanup**: Configurable retention period

### Configuration Flexibility

- **Environment Variables**: Configure via `BACKUP_SOURCE_DIR`, `BACKUP_DEST_DIR`
- **Configuration File**: JSON-based configuration support
- **Command-Line Arguments**: Override any setting via CLI
- **Cross-Platform**: Works on Windows, Linux, and macOS

## Quick Start

### Basic Usage

```bash
# Daily incremental backup (default)
python backup.py

# Weekly full backup
python backup.py --weekly

# Custom source and destination
python backup.py --source /path/to/source --dest /path/to/backups

# Use configuration file
python backup.py --config config.json
```

### Environment Variables

```bash
# Set backup directories
export BACKUP_SOURCE_DIR="/home/user/projects"
export BACKUP_DEST_DIR="/mnt/backup/projects"
export BACKUP_KEEP_DAYS=60
export BACKUP_ENABLE_GIT=true

# Run backup
python backup.py
```

### Health Check

```bash
# Check backup system status
python health_check.py

# Check specific backup directory
python health_check.py --backup-dir /path/to/backups
```

## Security Features

### 1. Path Traversal Protection

The system includes comprehensive path traversal protection:

```python
def _validate_path(self, base_path, relative_path):
    """
    SECURITY: Validate that resolved path stays within base directory

    Prevents attacks like:
    - ../../../etc/passwd
    - /absolute/path/outside/base
    - Symlinks to sensitive areas
    """
    try:
        full_path = (base_path / relative_path).resolve()
        full_path.relative_to(base_path)  # Raises ValueError if outside
        return full_path
    except (ValueError, OSError):
        raise ValueError(f"Security violation: Path escapes base directory")
```

**What this prevents:**
- Directory traversal attacks (e.g., `../../sensitive/file`)
- Absolute path injection
- Symlink-based escapes
- Malicious path manipulation

### 2. Command Injection Prevention

All subprocess calls use `shell=False`:

```python
subprocess.run(
    ["git", "status", "--porcelain"],
    shell=False,  # SECURITY: Prevents command injection
    timeout=10
)
```

**What this prevents:**
- Shell metacharacter injection (`;`, `|`, `&&`)
- Command chaining attacks
- Environment variable manipulation
- Arbitrary command execution

### 3. Input Validation

- All paths are resolved to absolute paths
- File patterns are validated before use
- Configuration values are type-checked
- Timeouts on all subprocess calls

## Installation

### Prerequisites

- Python 3.7+
- Git (optional, for git backup features)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/production-backup-system.git
cd production-backup-system
```

2. Create configuration file (optional):
```bash
cp config.example.json config.json
# Edit config.json with your settings
```

3. Run your first backup:
```bash
python backup.py --source ./myproject --dest ./backups
```

See [SETUP.md](SETUP.md) for detailed installation instructions.

## Configuration

### Configuration File (config.json)

```json
{
  "source_dir": "/path/to/source",
  "backup_dir": "/path/to/backups",
  "keep_days": 30,
  "enable_git": true,
  "file_patterns": [
    "*.py", "*.js", "*.ts", "*.md", "*.json"
  ],
  "exclude_dirs": [
    "node_modules", ".venv", "__pycache__", ".git"
  ],
  "exclude_extensions": [
    ".mp4", ".zip", ".tar.gz"
  ]
}
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `BACKUP_SOURCE_DIR` | Source directory to backup | Current directory |
| `BACKUP_DEST_DIR` | Backup destination | `./backups` |
| `BACKUP_KEEP_DAYS` | Retention period (days) | `30` |
| `BACKUP_ENABLE_GIT` | Enable git backup | `true` |

## Usage Examples

### Daily Automated Backup

```bash
# Linux/macOS crontab
0 2 * * * cd /path/to/project && python backup.py

# Windows Task Scheduler
python C:\path\to\backup.py --source C:\Projects --dest D:\Backups
```

### Weekly Full Backup

```bash
# Run every Sunday at 3 AM
0 3 * * 0 python backup.py --weekly
```

### Docker Container Backup

```bash
python backup.py \
  --source /var/lib/docker/volumes \
  --dest /mnt/backup/docker \
  --config docker-backup.json
```

### Multiple Projects

```bash
# Backup multiple projects
for project in project1 project2 project3; do
  python backup.py \
    --source /home/user/$project \
    --dest /backups/$project
done
```

## Architecture

```
production-backup-system/
├── backup.py              # Main backup system (470+ LOC)
├── health_check.py        # Health monitoring utility
├── config.example.json    # Example configuration
├── README.md             # This file
├── SECURITY.md           # Security documentation
├── SETUP.md              # Setup guide
├── CONTRIBUTING.md       # Contribution guidelines
├── VULNERABILITY_DISCLOSURE.md  # Security reporting
├── LICENSE               # MIT License
└── .gitignore           # Git ignore rules
```

## Backup Process Flow

1. **Initialization**
   - Load configuration from file/env/args
   - Validate and resolve all paths
   - Create backup destination directory

2. **Manifest Creation**
   - Scan source directory for matching files
   - Calculate SHA-256 checksums
   - Build file inventory with metadata

3. **Backup Execution**
   - Incremental: Compare with previous manifest, copy changed files
   - Full: Copy all files regardless of changes
   - Apply path validation for each file

4. **Post-Backup**
   - Save manifest with checksums
   - Update latest manifest pointer
   - Generate recovery report
   - Cleanup old backups (if retention period exceeded)

5. **Git Backup** (optional)
   - Check for uncommitted changes
   - Create commit with timestamp
   - Push to remote repository

## File Integrity

Every backup includes SHA-256 checksums in the manifest:

```json
{
  "backup_date": "20250106_143022",
  "source_directory": "/home/user/project",
  "file_count": 156,
  "total_size_mb": 45.2,
  "checksums": {
    "src/main.py": "a7f3c9e8b1d4...",
    "README.md": "d4e1f9a2c8b3..."
  }
}
```

## Recovery

### Restore from Latest Backup

```bash
# Find latest backup
cd /path/to/backups

# Restore all files
cp -r incremental_20250106_143022/* /path/to/source/

# Or restore specific file
cp incremental_20250106_143022/src/main.py /path/to/source/src/
```

### Verify Backup Integrity

```bash
# Check backup health
python health_check.py

# Verify checksums (coming soon)
python backup.py --verify
```

## Performance

- **Incremental backups**: Only copies changed files (fast)
- **Chunked checksum calculation**: Handles large files efficiently
- **Parallel-ready**: Can backup multiple projects in parallel
- **Low memory footprint**: Streams files instead of loading into memory

## Tested With

- Python 3.7 - 3.12
- Windows 10/11
- Ubuntu 20.04 LTS / 22.04 LTS
- macOS 12+ (Monterey and later)

## Statistics

- **Lines of Code**: 470+
- **Security Features**: 5 major protections
- **Test Coverage**: Coming soon
- **Production Ready**: Yes

## Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/production-backup-system/issues)
- **Security**: See [VULNERABILITY_DISCLOSURE.md](VULNERABILITY_DISCLOSURE.md)
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Documentation**: See [SETUP.md](SETUP.md)

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Acknowledgments

Created with security and reliability as top priorities. Built for production use with real-world requirements in mind.

---

**Security-hardened. Production-ready. Built to protect your work.**
