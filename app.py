import argparse, pathlib
from prompt import BULLETS_PROMPT, COVER_LETTER_PROMPT
from ollama_client import generate

def read_text(p: str) -> str:
    return pathlib.Path(p).read_text(encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume", default="samples/resume.txt")
    ap.add_argument("--jd", default="samples/jd.txt")
    ap.add_argument("--bullets_only", action="store_true")
    args = ap.parse_args()

    resume = read_text(args.resume)
    jd = read_text(args.jd)

    bullets = generate(BULLETS_PROMPT.format(jd=jd, resume=resume), temperature=0.25, max_tokens=300)
    print("\n=== ATS Bullets ===")
    print(bullets)

    if not args.bullets_only:
        letter = generate(COVER_LETTER_PROMPT.format(jd=jd, resume=resume), temperature=0.3, max_tokens=220)
        print("\n=== Short Cover Letter ===")
        print(letter)

if __name__ == "__main__":
    main()
