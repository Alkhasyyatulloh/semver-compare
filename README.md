# semver-compare

Parse, compare, and bump semantic versions (major.minor.patch).

## Features
- Compare two versions (-1/0/1, prerelease aware)
- Bump major, minor, or patch
- Validates input strictly
- No external dependencies

## Usage

```bash
python3 semver_compare.py 1.2.3 --bump minor
python3 semver_compare.py --help
```

## Tests

```bash
python3 -m unittest test_semver_compare -v
```

## License

MIT
