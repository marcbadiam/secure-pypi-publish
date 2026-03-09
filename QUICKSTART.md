# Quick Start Guide

## What This Skill Does

Automates the entire process of setting up secure PyPI publishing for your Python package using modern best practices (2024-2025):

1. **Validates** your project structure
2. **Guides** you through PEP 440 versioning interactively
3. **Updates** your version automatically
4. **Creates** a GitHub Actions workflow
5. **Provides** step-by-step instructions to complete setup

## Quick Usage

Just activate the skill in your agent:

```
/setup PyPI publishing for my package
```

The skill will:
- Detect your project type (pyproject.toml, setup.py, or setup.cfg)
- Show current version and ask what type of release you want
- Update the version in your config file
- Create `.github/workflows/pypi-publish.yml`
- Give you copy-paste commands to finish

## What You'll Need

✓ A Python package with `pyproject.toml`, `setup.py`, or `setup.cfg`
✓ Git repository with remote configured
✓ GitHub account
✓ PyPI account

## Security Features

- **No API tokens** in your repository
- Uses **Trusted Publishers** (OIDC) for authentication
- **GitHub Environments** for deployment protection
- Automatic token generation per deployment

## Time to Complete

- Skill execution: ~2 minutes
- Manual steps: ~5 minutes
- **Total**: ~7 minutes to full setup

## Next Steps After Skill Execution

1. Configure Trusted Publisher on PyPI (2 min)
2. Create GitHub Environment (1 min)
3. Commit and push (1 min)
4. Create version tag (30 sec)

Done! Your package will be published automatically when you push tags.
