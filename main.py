# Entry for make.fun bounty u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.
# Judge criteria, in order: one sentence, at most 25 words, a loading
# screen tip for adult life; laugh from a small familiar chore; one
# clean turn; second-person fake-helpful voice; quotable on re-read.
# The laundry chair is the chore; Sunday's re-wash is the turn.
import os, sys
ENTRY = "Tip: The laundry chair is not storage. It is a loading screen for clothes you will re-wash on Sunday."
MAX_CHARS = 160
def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as f: f.write(ENTRY+"\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
