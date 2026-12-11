"""DataQuality AI - roda as checagens localmente (pandas).

Rodar: python run_local.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import checagens

if __name__ == "__main__":
    checagens.main()
