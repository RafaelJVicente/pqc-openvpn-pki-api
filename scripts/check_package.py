"""Validate the generated Python wheel."""

from pathlib import Path
from zipfile import ZipFile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DIST_DIRECTORY = PROJECT_ROOT / "dist"

REQUIRED_FILES = {
    "pqc_openvpn_pki_api/__init__.py",
    "pqc_openvpn_pki_api/main.py",
    "pqc_openvpn_pki_api/config.py",
    "pqc_openvpn_pki_api/interfaces/web/templates/index.html",
}


def main() -> None:
    wheels = sorted(DIST_DIRECTORY.glob("*.whl"))

    if len(wheels) != 1:
        msg = f"Expected exactly one wheel, found {len(wheels)}"
        raise RuntimeError(msg)

    wheel = wheels[0]

    print(f"Validating wheel: {wheel.name}")

    with ZipFile(wheel) as archive:
        packaged_files = set(archive.namelist())

    missing_files = REQUIRED_FILES - packaged_files

    if missing_files:
        missing = "\n".join(sorted(missing_files))
        msg = f"Missing required package resources:\n{missing}"
        raise RuntimeError(msg)

    print("Wheel validation completed successfully.")


if __name__ == "__main__":
    main()
