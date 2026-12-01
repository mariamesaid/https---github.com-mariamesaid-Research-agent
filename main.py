
from src.llm import llm
from src.config import config as cfg
print("llm.model_kwargs:", getattr(llm, "model_kwargs", None))
print("config type:", type(cfg))

import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT / "src"))

import config as _config  # noqa: F401,E402
from agent import run_research, research_agent  # noqa: E402

REPORTS_DIR = ROOT / "reports"


def save_report(question: str, report: str) -> Path:
    """Save the report as a markdown file and return its path."""
    REPORTS_DIR.mkdir(exist_ok=True)
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", question).strip("_")[:40] or "report"
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = REPORTS_DIR / f"{stamp}_{slug}.md"
    path.write_text(f"# {question}\n\n{report}\n", encoding="utf-8")
    return path


def research(question: str) -> None:
    print("\nResearching... this can take a moment.\n")
    try:
        report = run_research(question)
    except Exception as exc:  # keep the loop alive on API/network errors
        print(f"Error while researching: {exc}\n")
        return

    print("=" * 60)
    print(report)
    print("=" * 60)

    path = save_report(question, str(report))
    print(f"\nSaved to: {path}\n")


def main() -> None:
    # One-shot mode: python main.py "question"
    if len(sys.argv) > 1:
        research(" ".join(sys.argv[1:]))
        return

    # Interactive mode
    print("Research Agent. Type a question, or 'exit' to quit.\n")
    while True:
        try:
            q = input("Question> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not q:
            continue
        if q.lower() in {"exit", "quit", "q"}:
            print("Goodbye.")
            break

        research(q)


if __name__ == "__main__":
    main()