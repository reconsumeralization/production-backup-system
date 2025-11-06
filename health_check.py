#!/usr/bin/env python3
"""
Backup Health Check - Monitor backup system status and integrity

Provides health dashboard and verification tools
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime, timedelta
import subprocess

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def check_backup_health(backup_dir=None):
    """Check backup system health and display status"""

    # Determine backup directory
    backup_base = Path(
        backup_dir or
        os.getenv('BACKUP_DEST_DIR') or
        './backups'
    ).resolve()

    print("\n" + "="*70)
    print("BACKUP HEALTH DASHBOARD")
    print("="*70 + "\n")

    # Check if backup directory exists
    if not backup_base.exists():
        print("[ERROR] Backup directory not found!")
        print(f"  Expected location: {backup_base}")
        print("  Run: python backup.py")
        return False

    print(f"[Backup Location]")
    print(f"  {backup_base}\n")

    # Load latest manifest
    manifest_path = backup_base / "latest_manifest.json"
    if manifest_path.exists():
        with open(manifest_path) as f:
            manifest = json.load(f)

        backup_date = datetime.strptime(manifest['backup_date'], "%Y%m%d_%H%M%S")
        hours_ago = (datetime.now() - backup_date).total_seconds() / 3600

        print(f"[Latest Backup Status]")
        print(f"  Date: {backup_date.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Age: {hours_ago:.1f} hours ago")
        print(f"  Files: {manifest['file_count']:,}")
        print(f"  Size: {manifest['total_size_mb']} MB")
        print(f"  Source: {manifest['source_directory']}")

        # Health status
        if hours_ago > 48:
            print("  Status: [WARNING] Backup is over 48 hours old!")
            health_ok = False
        elif hours_ago > 24:
            print("  Status: [NOTICE] Backup is getting old (>24h)")
            health_ok = True
        else:
            print("  Status: [OK] Backup is fresh")
            health_ok = True
    else:
        print("[ERROR] No backup manifest found")
        print("  Run: python backup.py")
        health_ok = False

    print()

    # Count backups
    incremental = list(backup_base.glob("incremental_*"))
    full = list(backup_base.glob("full_*"))

    print(f"[Backup Inventory]")
    print(f"  Incremental backups: {len(incremental)}")
    print(f"  Full backups: {len(full)}")

    if full:
        latest_full = max(full, key=lambda p: p.name)
        print(f"  Latest full backup: {latest_full.name}")

    if not incremental and not full:
        print("  [WARNING] No backups found!")
        health_ok = False

    print()

    # Check git status if source is provided
    if manifest_path.exists():
        with open(manifest_path) as f:
            manifest = json.load(f)
            source_dir = Path(manifest.get('source_directory', ''))

            if source_dir.exists() and (source_dir / '.git').exists():
                print("[Git Repository Status]")
                try:
                    # Check for uncommitted changes
                    result = subprocess.run(
                        ["git", "status", "--porcelain"],
                        capture_output=True,
                        text=True,
                        cwd=source_dir,
                        shell=False,
                        timeout=5
                    )

                    if result.stdout.strip():
                        print(f"  [NOTICE] {len(result.stdout.strip().split(chr(10)))} uncommitted changes")
                    else:
                        print("  [OK] Working directory clean")

                    # Check remotes
                    result = subprocess.run(
                        ["git", "remote", "-v"],
                        capture_output=True,
                        text=True,
                        cwd=source_dir,
                        shell=False,
                        timeout=5
                    )

                    if result.stdout:
                        remotes = [line.split()[0] for line in result.stdout.strip().split('\n') if '(push)' in line]
                        print(f"  Remotes configured: {', '.join(remotes)}")
                    else:
                        print("  [NOTICE] No git remotes configured")

                except Exception as e:
                    print(f"  [WARNING] Could not check git status: {e}")

                print()

    # Summary
    print("="*70)
    if health_ok:
        print("BACKUP SYSTEM STATUS: HEALTHY")
    else:
        print("BACKUP SYSTEM STATUS: NEEDS ATTENTION")
    print("="*70 + "\n")

    return health_ok


def main():
    """Main entry point with argument parsing"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Check backup system health and status'
    )
    parser.add_argument(
        '--backup-dir',
        help='Backup directory to check (default: ./backups or BACKUP_DEST_DIR env)'
    )

    args = parser.parse_args()

    try:
        health_ok = check_backup_health(args.backup_dir)
        sys.exit(0 if health_ok else 1)
    except Exception as e:
        print(f"\nERROR: Health check failed: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()
