import argparse, re
PAT = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$")
def parse_version(v):
    m = PAT.match(v.strip().lstrip("v"))
    if not m: raise ValueError(f"invalid semver: {v}")
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4) or "")
def compare(a, b):
    pa, pb = parse_version(a), parse_version(b)
    if pa[:3] != pb[:3]: return -1 if pa[:3] < pb[:3] else 1
    if pa[3] == pb[3]: return 0
    if not pa[3]: return 1
    if not pb[3]: return -1
    return -1 if pa[3] < pb[3] else 1
def bump(v, part):
    major, minor, patch, _ = parse_version(v)
    if part == "major": return f"{major+1}.0.0"
    if part == "minor": return f"{major}.{minor+1}.0"
    return f"{major}.{minor}.{patch+1}"
def main(argv=None):
    p = argparse.ArgumentParser(description="Compare or bump semver")
    p.add_argument("version"); p.add_argument("other", nargs="?"); p.add_argument("--bump", choices=["major","minor","patch"])
    a = p.parse_args(argv)
    if a.bump: print(bump(a.version, a.bump))
    elif a.other: print(compare(a.version, a.other))
    else: print(parse_version(a.version))
    return 0
if __name__ == "__main__": raise SystemExit(main())
