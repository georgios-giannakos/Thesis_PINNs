"""Check the study checkout. --archive points to the directory containing giannakos/."""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import re
import statistics
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def require(test, message):
    if not test:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check_file(path, digest, base):
    require(path.resolve().is_relative_to(base.resolve()), path)
    require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, path)


def verify(archive):
    cases = {}
    files = samples = invalid = inputs = links = 0
    for result in sorted(ROOT.glob("models/*/*/result.json")):
        case = json.loads(result.read_text(encoding="utf-8"))
        folder, key = result.parent, case["key"]
        require(key not in cases and folder == ROOT / case["path"] and key == folder.name, key)
        cases[key] = case
        for name in ("README.md", "fields.png", "src/" + case["entry"]):
            require((folder / name).is_file(), folder / name)
        for name, digest in case["source_hashes"].items():
            check_file(folder / "src" / name, digest, folder)
            files += 1
        evidence = rows(folder / "evidence.csv")
        require({"near", "far"} <= {r["role"] for r in evidence}, key)
        for r in evidence:
            require(re.fullmatch("[0-9a-f]{64}", r["sha256"]), r)
            if archive:
                check_file(archive / r["file"], r["sha256"], archive)
            inputs += 1
        stats = rows(folder / "field_statistics.csv")
        for zone in ("near", "far"):
            group = [r for r in stats if r["zone"] == zone]
            require({"u", "v", "p"} <= {r["quantity"] for r in group}, key)
            require(len({r["n"] for r in group}) == 1, key)
            for row in group:
                n, bad = int(row["n"]), int(row["invalid"])
                require(n > 0 and 0 <= bad <= n, row)
                samples += n
                invalid += bad
                if bad < n:
                    lo, mean, hi, rms = (float(row[t]) for t in ("minimum", "mean", "maximum", "rms"))
                    require(lo <= mean <= hi and math.isfinite(rms) and abs(mean) <= rms + 1e-12, row)
                else:
                    require(not row["mean"] and not row["rms"], row)
    require(len(cases) == 41, "Expected 41 cases")
    for filename in ("matrix", "forces"):
        table = rows(ROOT / "results" / (filename + ".csv"))
        require(len(table) == len(cases) and set(cases) == {row["case"] for row in table}, filename)
    for row in table:
        if row["CD"]:
            require(math.isclose(float(row["CD"]), float(row["CDp"]) + float(row["CDv"]), abs_tol=1e-10), row)
    for row in table:
        if row["case"] not in ("M12", "M16", "M17"):
            continue
        profiles = rows(ROOT / "results" / (row["case"] + "_profiles.csv"))
        require(len(profiles) == 199, row["case"])
        for field in ("Cp", "Cf"):
            pairs = [(float(r[field + "_" + side]), float(r[field + "_reference"]))
                     for r in profiles for side in ("upper", "lower")]
            rmse = math.sqrt(statistics.mean((p - ref)**2 for p, ref in pairs))
            require(math.isclose(rmse, float(row[field + "_RMSE_SA"])), row)
            if field == "Cf":
                ratio = statistics.median(p / ref for p, ref in pairs)
                require(math.isclose(ratio, float(row["Cf_median_ratio_SA"])), row)
    for row in rows(ROOT / "results" / "historical.csv"):
        drag = float(row["cd"])
        require(math.isclose(drag, float(row["cdp"]) + float(row["cdv"]), abs_tol=1e-10), row)
        require(math.isclose(100 * float(row["cdv"]) / drag, float(row["frac"])), row)
    for md in [ROOT / "README.md", *ROOT.glob("docs/*.md"), *ROOT.glob("models/*/*/README.md")]:
        for href in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
            if href.startswith(("http://", "https://", "#")):
                continue
            target = (md.parent / unquote(href.split("#")[0])).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), (md, href))
            links += 1
    print(f"Verified {len(cases)} cases, {files} source files, {links} local links, {samples} field values ({invalid} invalid).")
    print(inputs, "archive hashes verified." if archive else "archive hashes listed. Supply --archive to check them.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    verify(parser.parse_args().archive)
