# Contributing to Production Backup System

Thank you for considering contributing to the Production Backup System! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Security](#security)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors.

### Expected Behavior

- Be respectful and constructive
- Welcome newcomers and help them learn
- Focus on what is best for the project
- Show empathy towards other contributors

### Unacceptable Behavior

- Harassment, discrimination, or offensive comments
- Trolling or insulting/derogatory comments
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## How to Contribute

### Reporting Bugs

Before creating a bug report:

1. **Check existing issues** to avoid duplicates
2. **Use the latest version** to ensure bug hasn't been fixed
3. **Collect information**:
   - Python version
   - Operating system
   - Error messages and stack traces
   - Steps to reproduce
   - Expected vs actual behavior

Create a bug report with:

```markdown
**Description**
Clear description of the bug

**To Reproduce**
Steps to reproduce the behavior:
1. Configure with...
2. Run command...
3. See error...

**Expected Behavior**
What you expected to happen

**Actual Behavior**
What actually happened

**Environment**
- OS: [e.g., Ubuntu 22.04]
- Python: [e.g., 3.11.2]
- Version: [e.g., 1.0.0]

**Additional Context**
Any other relevant information
```

### Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

1. **Use case**: Why is this enhancement needed?
2. **Proposed solution**: How should it work?
3. **Alternatives considered**: Other approaches you've thought about
4. **Additional context**: Screenshots, examples, references

### Documentation Improvements

Documentation contributions are valuable:

- Fix typos or unclear explanations
- Add examples or use cases
- Improve setup instructions
- Translate documentation
- Add diagrams or visualizations

## Development Setup

### Prerequisites

- Python 3.7+
- Git
- Text editor or IDE

### Setup Development Environment

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR-USERNAME/production-backup-system.git
cd production-backup-system

# Add upstream remote
git remote add upstream https://github.com/ORIGINAL-OWNER/production-backup-system.git

# Create virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate  # Windows

# Install development dependencies (if any)
pip install -r requirements-dev.txt  # If this file exists
```

### Running Tests

```bash
# Run basic functionality test
python backup.py --source ./test-data --dest ./test-backups

# Run health check
python health_check.py --backup-dir ./test-backups

# Clean up test files
rm -rf ./test-backups
```

## Coding Standards

### Python Style Guide

Follow [PEP 8](https://pep8.org/) with these guidelines:

**Indentation**: 4 spaces (no tabs)

```python
def example_function():
    if condition:
        do_something()
    return result
```

**Line Length**: Maximum 100 characters (flexible for readability)

**Naming Conventions**:
- `snake_case` for functions and variables
- `PascalCase` for classes
- `UPPER_CASE` for constants

```python
MAX_RETRY_COUNT = 3

class BackupSystem:
    def __init__(self):
        self.source_dir = None

    def create_backup(self):
        pass
```

**Documentation**:

```python
def validate_path(base_path, relative_path):
    """
    Validate that resolved path stays within base directory.

    Args:
        base_path: The base directory that paths must stay within
        relative_path: The relative path to validate

    Returns:
        Validated full path

    Raises:
        ValueError: If path attempts to escape base directory
    """
    pass
```

### Security Considerations

**CRITICAL**: All code must follow security best practices:

1. **Never use `shell=True`** in subprocess calls
2. **Always validate paths** before file operations
3. **Sanitize user input** before use
4. **Handle errors gracefully** without leaking sensitive info
5. **Add timeouts** to subprocess calls

Example:

```python
# GOOD
subprocess.run(["git", "status"], shell=False, timeout=10)

# BAD
subprocess.run(f"git status {user_input}", shell=True)  # NEVER DO THIS
```

### Code Comments

- Use comments to explain **why**, not **what**
- Add `SECURITY:` comments for security-critical code
- Document complex algorithms or business logic

```python
# SECURITY: Validate path to prevent directory traversal
full_path = self._validate_path(base_path, relative_path)

# Use SHA-256 for file integrity (stronger than MD5/SHA1)
checksum = self._calculate_checksum(file_path)
```

## Testing

### Manual Testing Checklist

Before submitting a PR, test:

- [ ] Basic backup functionality
- [ ] Incremental backup (changed files only)
- [ ] Full backup (all files)
- [ ] Health check displays correctly
- [ ] Git integration (if enabled)
- [ ] Path validation rejects malicious paths
- [ ] Configuration loading (file, env, args)
- [ ] Error handling (invalid paths, permissions)
- [ ] Cleanup of old backups
- [ ] Cross-platform (test on Windows/Linux/macOS if possible)

### Test Cases

Create test files for your changes:

```python
# test_backup.py (example)
import pytest
from backup import BackupSystem

def test_path_validation():
    """Test that path traversal is prevented"""
    backup = BackupSystem()

    # Should raise ValueError
    with pytest.raises(ValueError):
        backup._validate_path("/home/user/backups", "../../etc/passwd")
```

## Pull Request Process

### Before Submitting

1. **Update documentation** if you changed functionality
2. **Test thoroughly** on your local system
3. **Follow coding standards** and security guidelines
4. **Write clear commit messages**
5. **Update CHANGELOG** (if exists)

### Commit Messages

Use clear, descriptive commit messages:

```
Add path validation to configuration file loading

- Validate all paths from config.json
- Add error handling for invalid paths
- Add tests for path validation
- Update documentation with security notes

Fixes #123
```

Format:
- **Subject line**: Imperative mood, max 50 chars
- **Body**: Explain what and why (not how)
- **Footer**: Reference issues, breaking changes

### Creating a Pull Request

1. **Update your fork**:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

2. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes** and commit:
   ```bash
   git add .
   git commit -m "Description of changes"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open Pull Request** on GitHub:
   - Click "New Pull Request"
   - Select your branch
   - Fill out the PR template
   - Link related issues

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix (non-breaking change)
- [ ] New feature (non-breaking change)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work)
- [ ] Documentation update

## Testing
- [ ] Tested locally
- [ ] Added/updated tests
- [ ] All tests pass

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review of code completed
- [ ] Commented complex code sections
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Security considerations addressed

## Related Issues
Fixes #(issue number)
```

### Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, PR will be merged
4. Your contribution will be credited

### After Your PR is Merged

1. Delete your feature branch
2. Update your local main branch
3. Celebrate! You've contributed!

## Security

**IMPORTANT**: For security vulnerabilities, do NOT create public issues.

See [VULNERABILITY_DISCLOSURE.md](VULNERABILITY_DISCLOSURE.md) for how to report security issues privately.

## Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Git commit history
- GitHub contributors page

## Questions?

If you have questions about contributing:

- Open a [Discussion](https://github.com/yourusername/production-backup-system/discussions)
- Check existing issues and documentation
- Reach out to maintainers

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to Production Backup System!**
