"""Write the one-sentence coding-agent prompt line to /output/entry.txt.

Final: target hallucinated APIs, the failure mode where an agent writes
a plausible call that does not exist in the library it is using. The
line was tightened from a longer draft so it opens with the prohibition,
names one concrete check (grep for the exact signature), and closes
with the fallback (say so) instead of leaving the agent to improvise.
"""

import os

SENTENCE = (
    "Never invent an API: grep this repo or the installed source for its "
    "exact signature before calling it, and if you can't find it, say so "
    "instead of writing the call."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
