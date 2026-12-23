"""Read-only, offline structural check; never connects to or modifies DSM."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).hexdigest()

def verify(stock, candidate, names):
    stock, candidate = Path(stock).resolve(), Path(candidate).resolve()
    if not stock.is_dir() or not candidate.is_dir() or stock == candidate:
        raise ValueError("Provide two separate existing directories")
    result = {}
    for name in names:
        # Only direct file names; never traverse outside the supplied directories.
        if Path(name).name != name or name in (".", "..") or "/" in name or "\\" in name:
            raise ValueError("Only direct file names are allowed")
        paths = [stock / name, stock / (name + ".gz"), candidate / name, candidate / (name + ".gz")]
        if any(p.is_symlink() or not p.is_file() for p in paths):
            raise ValueError(f"Missing file or symlink: {name}")
        old, oldgz, new, newgz = [p.read_bytes() for p in paths]
        if gzip.decompress(oldgz) != old:
            raise ValueError(f"Stock gzip mismatch: {name}")
        if gzip.decompress(newgz) != new:
            raise ValueError(f"Candidate gzip mismatch: {name}")
        if not new.startswith(old):
            raise ValueError(f"Vendor prefix changed: {name}")
        result[name] = {
            "stock_sha256": sha(old),
            "candidate_sha256": sha(new),
            "candidate_gzip_sha256": sha(newgz),
            "added_bytes": len(new) - len(old),
        }
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stock")
    parser.add_argument("candidate")
    parser.add_argument("--files", nargs="+", default=["style.css", "dsm.login.bundle.js"],
                        help="Actual same-build plain asset filenames with .gz companions")
    args = parser.parse_args()
    print(json.dumps(verify(args.stock, args.candidate, args.files), indent=2))
