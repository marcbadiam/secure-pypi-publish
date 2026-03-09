#!/usr/bin/env python3
"""
Validation script to check if a Python project is ready for secure-pypi-publish skill.

Run this script to verify your project structure before using the skill.
"""

import os
import sys
import re
from pathlib import Path


def check_git_repository():
    """Check if current directory is a Git repository."""
    git_dir = Path(".git")
    if git_dir.exists() and git_dir.is_dir():
        print("✓ Git repository detected")
        return True
    print("✗ Not a Git repository")
    return False


def check_git_remote():
    """Check if Git remote is configured."""
    import subprocess

    try:
        result = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            check=True,
        )
        remote_url = result.stdout.strip()
        print(f"✓ Git remote configured: {remote_url}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Git remote 'origin' not configured")
        return False


def detect_project_config():
    """Detect and validate project configuration file."""
    configs = {
        "pyproject.toml": parse_pyproject_toml,
        "setup.py": parse_setup_py,
        "setup.cfg": parse_setup_cfg,
    }

    for config_file, parser in configs.items():
        if Path(config_file).exists():
            print(f"✓ Found {config_file}")
            try:
                name, version = parser(config_file)
                if name and version:
                    print(f"  Package name: {name}")
                    print(f"  Version: {version}")
                    return True, config_file, name, version
                else:
                    print(f"✗ Could not extract name/version from {config_file}")
                    return False, config_file, None, None
            except Exception as e:
                print(f"✗ Error parsing {config_file}: {e}")
                return False, config_file, None, None

    print("✗ No configuration file found (pyproject.toml, setup.py, or setup.cfg)")
    return False, None, None, None


def parse_pyproject_toml(filepath):
    """Extract name and version from pyproject.toml."""
    content = Path(filepath).read_text()

    # Try [project] section first
    name_match = re.search(r'^name\s*=\s*["\']([^"\']+)["\']', content, re.MULTILINE)
    version_match = re.search(
        r'^version\s*=\s*["\']([^"\']+)["\']', content, re.MULTILINE
    )

    if not name_match or not version_match:
        # Try [tool.poetry] section
        name_match = re.search(
            r'^name\s*=\s*["\']([^"\']+)["\']', content, re.MULTILINE
        )
        version_match = re.search(
            r'^version\s*=\s*["\']([^"\']+)["\']', content, re.MULTILINE
        )

    name = name_match.group(1) if name_match else None
    version = version_match.group(1) if version_match else None
    return name, version


def parse_setup_py(filepath):
    """Extract name and version from setup.py."""
    content = Path(filepath).read_text()

    name_match = re.search(r'name\s*=\s*["\']([^"\']+)["\']', content)
    version_match = re.search(r'version\s*=\s*["\']([^"\']+)["\']', content)

    name = name_match.group(1) if name_match else None
    version = version_match.group(1) if version_match else None
    return name, version


def parse_setup_cfg(filepath):
    """Extract name and version from setup.cfg."""
    content = Path(filepath).read_text()

    name_match = re.search(r"^name\s*=\s*(.+)$", content, re.MULTILINE)
    version_match = re.search(r"^version\s*=\s*(.+)$", content, re.MULTILINE)

    name = name_match.group(1).strip() if name_match else None
    version = version_match.group(1).strip() if version_match else None
    return name, version


def check_source_code(package_name):
    """Check if source code directory or __init__.py exists."""
    if not package_name:
        print("⚠ Cannot check source code (no package name detected)")
        return True  # Don't fail if we can't check

    # Check for package directory
    package_dir = Path(package_name)
    if package_dir.exists() and package_dir.is_dir():
        init_file = package_dir / "__init__.py"
        if init_file.exists():
            print(f"✓ Package directory found: {package_name}/")
            print(f"  ✓ __init__.py exists")
            return True
        else:
            print(f"⚠ Package directory found but no __init__.py: {package_name}/")
            return True  # Don't fail, might be a namespace package

    # Check for any Python files in root
    py_files = list(Path(".").glob("*.py"))
    if py_files:
        print(f"✓ Python files found in root: {len(py_files)} file(s)")
        return True

    print("⚠ No obvious source code structure detected")
    return True  # Don't fail, might be unconventional structure


def validate_pep440_version(version):
    """Check if version follows PEP 440."""
    if not version:
        return False

    # Simple PEP 440 pattern
    pattern = r"^(\d+!)?(\d+(\.\d+)*)((a|b|rc|alpha|beta|c|pre|preview)(\d+)?)?(\.(post|rev|r)(\d+)?)?(\.dev(\d+)?)?$"
    if re.match(pattern, version, re.IGNORECASE):
        print(f"✓ Version follows PEP 440: {version}")
        return True
    else:
        print(f"⚠ Version might not follow PEP 440: {version}")
        return True  # Don't fail, let skill handle it


def main():
    """Run all validation checks."""
    print("=" * 70)
    print("Python Package Validation for secure-pypi-publish")
    print("=" * 70)
    print()

    checks = []

    print("1. Checking Git repository...")
    checks.append(check_git_repository())
    print()

    print("2. Checking Git remote...")
    checks.append(check_git_remote())
    print()

    print("3. Detecting project configuration...")
    config_ok, config_file, package_name, version = detect_project_config()
    checks.append(config_ok)
    print()

    print("4. Checking source code structure...")
    checks.append(check_source_code(package_name))
    print()

    if version:
        print("5. Validating PEP 440 version...")
        checks.append(validate_pep440_version(version))
        print()

    print("=" * 70)
    if all(checks):
        print("✅ All checks passed! Your project is ready for secure-pypi-publish")
        print()
        print("Next steps:")
        print("  1. Activate the skill in your AI agent")
        print("  2. Follow the interactive prompts")
        print("  3. Complete the manual setup steps")
        print("=" * 70)
        return 0
    else:
        print(
            "❌ Some checks failed. Please fix the issues above before using the skill."
        )
        print("=" * 70)
        return 1


if __name__ == "__main__":
    sys.exit(main())
