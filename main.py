import sys
from pathlib import Path
from hr_assistant.logger import get_logger
logger = get_logger(__name__)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Ensure project root is in sys.path so 'import hr_assistant' works regardless of CWD
root_dir = Path(__file__).resolve().parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))
logger.info(f"Project root directory: {root_dir}")

from hr_assistant.pipeline import ask, build_hr_assistant

def main():
    logger.info("=== CLI run started ===")
    agent = build_hr_assistant()
    print("Assistant ready!\n")

    demo_questions = [
        # "How many paid annual leave days do I get?",
        # "What is the notice period during probation?",
        # "Can I work from home every day?",
        "What is the notice period for interns, and how should they communicate it?",
        "How many leave days do interns get, and how do they apply?",
        "How many public holidays does Compass Consult observe in 2026? also goive me list of this"


    ]
 # pyrefly: ignore [parse-error]
    for question in demo_questions:
        print("=" * 60)
        print("QUESTION:", question)
        print("-" * 60)
        answer = ask(agent, question)
        print("ANSWER:", answer)
        print("=" * 60)
        print()
        logger.info("=== CLI run finished ===")

if __name__ == "__main__":
    main()
