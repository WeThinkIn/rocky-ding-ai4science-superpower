"""Compare the recorded rechecks with two public project checkouts, without running Lean."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
HOFFMAN = "170722534b4e796852ab0da09626d07a6e730e6d"
THETA = "8a87b04878421f5aa98d939e8abc6d9afd499312"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def revision(repo, commit):
    head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    check(head == commit, f"Expected {commit}, got {head}")
    subprocess.run(["git", "-C", str(repo), "diff", "--quiet", "HEAD", "--"], check=True)


def hoffman(repo):
    revision(repo, HOFFMAN)
    base = repo / "Hoffman_Lean4"
    run = read(HERE / "hoffman.json")
    release = read(base / "verification/ReleaseBuild.json")
    check(run["passed"] is True and run["mode"]["fresh_replay"], "Missing fresh replay")
    check(run["root_inventory_sha256"] == digest(repo / "SHA256SUMS"), "Inventory mismatch")
    check(len(run["inputs"]) == len(run["recompiled_modules"]) == 78, "Module count changed")
    for name, expected in run["inputs"].items():
        check(digest(base / name) == expected, f"Source mismatch in {name}")
    # The release predates the documentation update. Our run resumed an external build.
    different = {k for k in set(run) | set(release) if run.get(k) != release.get(k)}
    check(different == {"root_inventory_sha256", "mode"}, f"Unexpected differences {different}")
    modes = {k for k in run["mode"] if run["mode"][k] != release["mode"][k]}
    check(modes == {"no_existing_package_build_directories"}, f"Unexpected build modes {modes}")
    print("Hoffman: 78 module source hashes and the recorded mathematical checks agree.")


def obligations(report):
    check(report["passed"] is True, "Unsuccessful theorem run")
    rows = report["obligations"]
    check(len(rows) == report["exact_type_checks"] == 103, "Theorem count changed")
    check(len({row["id"] for row in rows}) == 103, "Duplicate theorem ID")
    check(all(r["passed"] is True and r["returncode"] == 0 for r in rows), "Theorem failure")
    return {r["id"]: (r["declaration"], sorted(r["axioms"])) for r in rows}


def theta(repo, objects):
    revision(repo, THETA)
    base = repo / "ArithmeticTheta_Lean4"
    reports = base / "verification"
    run = read(HERE / "theta.json")
    published = read(reports / "StatementReadabilityEndpointReport.json")
    check(run["input_manifest_sha256"] == digest(base / "SHA256SUMS"), "Manifest changed")
    for key in ("lean_version", "input_manifest_sha256", "allowed_axioms",
                "verified_existing_modules", "fresh_modules"):
        check(run[key] == published[key], f"Inconsistent field {key}")
    check(obligations(run) == obligations(published), "Different theorem names or axioms")
    records = read(reports / "StatementReadabilityBuildReport.json")["records"]
    check(len(records) == len({r["module"] for r in records}) == 1199, "Bad module inventory")
    for r in records:
        name = r["module"].replace(".", "/")
        source = base / "Lean" / (name + ".lean")
        check(digest(source) == r["source_sha256"], f"Source mismatch in {name}")
        if objects:
            check(digest(objects / (name + ".olean")) == r["object_sha256"],
                  f"Compiled file differs from the recorded build for {name}")
    qualifier = " and object" if objects else ""
    print(f"Theta: 1,199 source{qualifier} hashes and 103 theorem records agree.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hoffman_repo", type=Path)
    parser.add_argument("theta_repo", type=Path)
    parser.add_argument("--theta-objects", type=Path, help="Optional original lib/lean directory")
    args = parser.parse_args()
    hoffman(args.hoffman_repo)
    theta(args.theta_repo, args.theta_objects)
