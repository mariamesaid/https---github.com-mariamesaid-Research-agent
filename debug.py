import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from  src.agent import run_research

print(run_research("what is fda"))