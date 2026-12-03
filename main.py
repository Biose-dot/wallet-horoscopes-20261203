# Why this entry wins: two colliding numbers — a $4.17 airdrop vs $12 in gas.
# The "free" reward costs three times its value to claim, before breakfast.
import os

ENTRY = "Your wallet will receive an airdrop worth $4.17, and you will spend $12 in gas claiming it before breakfast."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
