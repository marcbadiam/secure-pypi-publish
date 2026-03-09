# PEP 440 - Version Identification and Dependency Specification

## Summary

PEP 440 defines the standard for Python package versioning. This reference covers the essential aspects for the `secure-pypi-publish` skill.

## Version Format

### Basic Versions (Final Releases)

```
MAJOR.MINOR.PATCH
```

**Examples:**
- `1.0.0` - First stable version
- `2.3.4` - Specific version
- `0.1.0` - Initial development version

**Increment rules:**
- **MAJOR**: Incompatible changes with previous versions
- **MINOR**: New compatible functionality
- **PATCH**: Compatible bug fixes

### Pre-releases

Pre-releases allow publishing test versions before the final release.

#### Alpha (a)
- **Purpose**: Active development, unstable API
- **Format**: `X.Y.ZaN`
- **Examples**: `1.0.0a1`, `1.0.0a2`, `2.3.4a1`
- **Usage**: Experimental features, frequent changes

#### Beta (b)
- **Purpose**: Complete functionality, bug hunting
- **Format**: `X.Y.ZbN`
- **Examples**: `1.0.0b1`, `1.0.0b2`, `2.3.4b1`
- **Usage**: Broad testing, mostly stable API

#### Release Candidate (rc)
- **Purpose**: Final candidate, last review
- **Format**: `X.Y.ZrcN`
- **Examples**: `1.0.0rc1`, `1.0.0rc2`, `2.3.4rc1`
- **Usage**: Final testing, only critical fixes

### Order of Precedence

Versions are ordered from lowest to highest:

```
1.0.0a1 < 1.0.0a2 < 1.0.0b1 < 1.0.0b2 < 1.0.0rc1 < 1.0.0rc2 < 1.0.0
```

**Rule:** Alpha < Beta < Release Candidate < Final

## Release Sequence Examples

### Typical Development Sequence

```
# Initial development
1.0.0a1  → First alpha
1.0.0a2  → Second alpha (more features)
1.0.0a3  → Third alpha

# Functionality testing
1.0.0b1  → First beta (feature complete)
1.0.0b2  → Second beta (bug fixes)

# Final candidate
1.0.0rc1 → First release candidate
1.0.0rc2 → Second RC (if critical bugs were found)

# Final release
1.0.0    → Stable version
```

### Sequence with Patches

```
1.0.0    → Initial release
1.0.1    → First bug fix
1.0.2    → Second bug fix
1.1.0    → New functionality (minor)
1.1.1a1  → Alpha of patch
1.1.1    → Patch release
2.0.0    → Breaking changes (major)
```

## Complete PEP 440 Format

```
[N!]N(.N)*[{a|b|rc}N][.postN][.devN]
```

### Optional Components

#### Post-releases (`.postN`)
- **Usage**: Minor post-release fixes (documentation, etc.)
- **Examples**: `1.0.0.post1`, `1.0.0.post2`
- **Order**: `1.0.0 < 1.0.0.post1 < 1.0.0.post2 < 1.0.1`

#### Development releases (`.devN`)
- **Usage**: Unstable development versions
- **Examples**: `1.0.0.dev1`, `1.0.0a1.dev1`
- **Order**: `1.0.0.dev1 < 1.0.0a1.dev1 < 1.0.0a1 < 1.0.0`

#### Epoch (`N!`)
- **Usage**: Changes in versioning scheme
- **Examples**: `1!1.0.0`, `2!1.0.0`
- **Order**: `1.0.0 < 1!1.0.0 < 2!1.0.0`

## Validations

### Valid Versions ✓

```
1.0.0
1.0.0a1
1.0.0b2
1.0.0rc1
2.3.4
0.1.0
10.20.30
1.0.0.post1
1.0.0.dev1
1.0.0a1.post1
1!1.0.0
```

### Invalid Versions ✗

```
v1.0.0          # No 'v' prefix in package version
1.0             # Missing PATCH
1.0.0-alpha1    # Use 'a' without hyphen
1.0.0_beta1     # Use 'b' without hyphen
1.0.0 RC1       # No spaces
1.0.0.0         # Maximum 3 numeric components
```

**Note:** Git tags can have a `v` prefix (e.g., `v1.0.0`), but the version in the package must NOT include it.

## Rules for the Skill

### When Calculating New Version

1. **If current version is final (e.g., `1.0.0`):**
   - Alpha: `1.0.1a1` or `1.1.0a1` (ask which)
   - Beta: `1.0.1b1` or `1.1.0b1`
   - RC: `1.0.1rc1` or `1.1.0rc1`
   - Stable: `1.0.1`, `1.1.0`, or `2.0.0`

2. **If current version is pre-release (e.g., `1.0.0b1`):**
   - Same type: increment iteration (`1.0.0b2`)
   - Next type: maintain base version (`1.0.0rc1`)
   - Final: remove suffix (`1.0.0`)

3. **Validate that new version is higher:**
   - `1.0.0a2` cannot follow `1.0.0b1`
   - `1.0.0` cannot follow `1.0.0.post1`

### Questions to User

For final versions, ask:
```
What version component should be incremented?

[1] Patch (X.Y.Z+1) - Bug fixes
[2] Minor (X.Y+1.0) - New features
[3] Major (X+1.0.0) - Breaking changes
```

For pre-releases, ask:
```
Base version for the pre-release:

Current: 1.0.0

[1] Use current base (1.0.0a1)
[2] Increment patch (1.0.1a1)
[3] Increment minor (1.1.0a1)
```

## Git Tag Usage Examples

```bash
# Create tag for alpha
git tag -a v1.0.0a1 -m "Release v1.0.0a1"

# Create tag for beta
git tag -a v1.0.0b1 -m "Release v1.0.0b1"

# Create tag for RC
git tag -a v1.0.0rc1 -m "Release v1.0.0rc1"

# Create tag for final
git tag -a v1.0.0 -m "Release v1.0.0"

# Push tags
git push origin v1.0.0a1
git push origin --tags  # Push all tags
```

## Validation Tools

### Python Commands

```python
from packaging.version import Version, InvalidVersion

# Validate version
try:
    v = Version("1.0.0a1")
    print(f"Valid: {v}")
    print(f"Public: {v.public}")
    print(f"Pre-release: {v.pre}")
    print(f"Post: {v.post}")
    print(f"Dev: {v.dev}")
except InvalidVersion as e:
    print(f"Invalid version: {e}")

# Compare versions
Version("1.0.0a1") < Version("1.0.0b1")  # True
Version("1.0.0rc1") < Version("1.0.0")    # True
```

### Validation with Twine

```bash
# Verify package metadata before publishing
twine check dist/*

# Check version that would be published
python setup.py --version
```

## References

- [PEP 440 - Official Specification](https://peps.python.org/pep-0440/)
- [Python Packaging User Guide](https://packaging.python.org/en/latest/)
- [Semantic Versioning](https://semver.org/) (inspiration, but PEP 440 is different)
- `packaging` library: `pip install packaging`
