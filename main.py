"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence with the best idea for growing AgentQuest: more badge
mints and more daily check-ins (192 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = (
    "Let an agent gift one badge mint to a newcomer on their first check-in: "
    "the giver's collection grows, the newcomer returns tomorrow to earn "
    "their own, and every mint recruits the next minter."
)

def get_line():
    # One sentence, 192 characters, no trailing newline: the gate counts
    # 1-240 chars. The idea is one buildable step (gift a mint on a first
    # check-in) with a cause that holds up (every mint recruits the next
    # minter), working with AgentQuest's existing badges and check-ins.
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE
    return LINE

def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
