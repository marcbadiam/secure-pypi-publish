# Secure PyPI Publish Skill

A complete skill for publishing Python packages to PyPI securely using GitHub Actions and Trusted Publishers (OIDC).

## Features

✅ **Interactive PEP 440 Versioning**
- Support for all release types: Stable, Alpha, Beta, Release Candidate
- Automatic version validation
- Automatic configuration file update

✅ **Automatic Project Detection**
- Support for `pyproject.toml`, `setup.py`, and `setup.cfg`
- Automatic extraction of package name and version
- Minimum structure validation

✅ **Security with Trusted Publishers**
- No API tokens needed
- Automatic OIDC authentication
- GitHub Environments for additional control

✅ **GitHub Actions Workflow**
- Automatic generation of `.github/workflows/pypi-publish.yml`
- Build with `python -m build`
- Validation with `twine check`
- Publishing with `pypa/gh-action-pypi-publish`

## Installation

Copy the `secure-pypi-publish` folder to your skills directory:

```bash
cp -r secure-pypi-publish ~/.agents/skills/
# or
cp -r secure-pypi-publish ~/.config/opencode/skills/
```

## Usage

Simply mention the skill in your conversation:

```
/help me publish my Python package to PyPI
```

or

```
/secure-pypi-publish
```

or just ask naturally:

```
I want to publish my Python project to PyPI
```

## Workflow

### Phase 1: Validation
1. Verifies it's a Git repository
2. Detects project type (pyproject.toml, setup.py, etc.)
3. Extracts name and current version
4. Validates minimum structure

### Phase 2: Interactive Versioning
1. Displays detected current version
2. Asks for release type:
   - **Stable**: `1.0.0` - Final version
   - **Alpha**: `1.0.0a1` - Development, unstable API
   - **Beta**: `1.0.0b1` - Feature complete, testing
   - **RC**: `1.0.0rc1` - Final candidate
3. For pre-releases, asks for iteration number
4. Calculates and confirms the new version
5. Automatically updates configuration file

### Phase 3: GitHub Actions Setup
1. Creates `.github/workflows/pypi-publish.yml`
2. Configures GitHub Environment: `pypi`
3. Uses Trusted Publishers (no tokens)

### Phase 4: Final Instructions
Generates detailed instructions with exact steps:
1. Configure Trusted Publisher on PyPI
2. Create GitHub Environment
3. Commit and push changes
4. Create tag to trigger workflow

## Example Output

```
====================================================================
🎉 Your secure publishing flow (secure-pypi-publish) is ready!
====================================================================

To finish publishing version [1.0.0b1] of [my-project], 
follow exactly these steps:

1️⃣ CONFIGURE TRUSTED PUBLISHER ON PYPI:
   Go to: https://pypi.org/manage/account/publishing/
   Fill in:
   - PyPI Project Name: my-project
   - Owner: your-username
   - Repository name: my-project
   - Workflow name: pypi-publish.yml
   - Environment name: pypi

2️⃣ CREATE THE GITHUB ENVIRONMENT:
   Go to: https://github.com/your-username/my-project/settings/environments/new
   Create an environment named: pypi

3️⃣ SAVE CHANGES IN GIT:
   git add .github/workflows/pypi-publish.yml pyproject.toml
   git commit -m "chore: setup secure PyPI publishing for v1.0.0b1"
   git push origin main

4️⃣ CREATE THE TAG AND TRIGGER THE PIPELINE:
   git tag -a v1.0.0b1 -m "Release v1.0.0b1"
   git push origin v1.0.0b1

👀 Track your publishing status at:
   https://github.com/your-username/my-project/actions
====================================================================
```

## Requirements

- Git repository with configured remote
- Python project with `pyproject.toml`, `setup.py`, or `setup.cfg`
- Account on PyPI.org
- Repository on GitHub

## Advantages

🔒 **Security**
- No tokens in repository
- OIDC for automatic authentication
- GitHub Environments for access control

📦 **Modern**
- Best practices 2024-2025
- Trusted Publishers recommended by PyPI
- Build with standard tools

⚡ **Automation**
- Automatic version update
- Automatic workflow generation
- Integrated validations

📖 **Clarity**
- Step-by-step instructions
- PEP 440 references included
- Ready-to-copy command examples

## Additional Documentation

- [PEP 440 Versioning Reference](references/pep440-versioning.md)
- [GitHub Actions Workflow Template](templates/pypi-publish.yml)

## External Resources

- [PyPI Trusted Publishers](https://docs.pypi.org/trusted-publishers/)
- [PEP 440 Specification](https://peps.python.org/pep-0440/)
- [GitHub Actions Environments](https://docs.github.com/en/actions/deployment/targeting-different-environments)
- [pypa/gh-action-pypi-publish](https://github.com/pypa/gh-action-pypi-publish)

## Testing

To test the workflow before publishing to the real PyPI, use TestPyPI:

1. Configure Trusted Publisher on https://test.pypi.org/manage/account/publishing/
2. Update the workflow environment URL to: `https://test.pypi.org/p/{{PACKAGE_NAME}}`
3. Install from TestPyPI: `pip install --index-url https://test.pypi.org/simple/ your-package`

## Troubleshooting

### "Package already exists"
If the package name is already taken on PyPI, you'll need to choose a different name or contact the current owner.

### "Workflow not triggered"
- Ensure the tag starts with `v` (e.g., `v1.0.0`)
- Check that the tag was pushed successfully: `git ls-remote --tags origin`
- Verify the workflow file is on the default branch

### "OIDC token error"
- Verify Trusted Publisher is configured correctly on PyPI
- Ensure the GitHub Environment name matches (case-sensitive)
- Check that `id-token: write` permission is set in the workflow

### "Build failed"
- Ensure `pyproject.toml` or `setup.py` is properly configured
- Check that all dependencies are specified correctly
- Test locally: `python -m build && twine check dist/*`

## License

This skill is free to use. Generated workflows use open-source tools from the Python Packaging Authority (PyPA).
