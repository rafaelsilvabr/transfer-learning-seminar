import os
from pathlib import Path

# Caches ficam junto aos dados ignorados, inclusive em máquinas sem home gravável.
ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("KERAS_HOME", str(ROOT / "data/keras"))
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / "data/matplotlib"))
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
