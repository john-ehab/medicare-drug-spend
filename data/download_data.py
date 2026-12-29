"""Fetch the CMS Part D geography and drug file.

Source: Medicare Part D Prescribers - by Geography and Drug, 2023.
        Centers for Medicare & Medicaid Services.
        Public use file, public domain, no data use agreement.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

URL = ("https://data.cms.gov/sites/default/files/2025-04/"
       "9fe6b8a6-0cb9-4b7c-9760-87800da010a8/MUP_DPR_RY25_P04_V10_DY23_Geo.csv")
SHA256 = "876ff262c8a3eb0b8fca312f2004f14d42a8bfd01829e0695d64e34b5191f4f8"
ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "data" / "raw" / "partd_geo23.csv"


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    if not TARGET.exists():
        print(f"downloading {URL}")
        subprocess.run(["curl", "-sSL", "--max-time", "300", "-o", str(TARGET), URL], check=True)
    digest = hashlib.sha256(TARGET.read_bytes()).hexdigest()
    if digest != SHA256:
        sys.exit(f"checksum mismatch\n expected {SHA256}\n got      {digest}")
    print(f"verified {TARGET} ({TARGET.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
