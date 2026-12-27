# The plant pleads wounded dignity, not plain thirst.
# Twist: the sitter watered a plastic fern and praised it as low-maintenance.
# One sentence, specific insult, punchline lands on the final phrase.
import os

LINE = "I didn't die of thirst while you were away; I died of insult after your neighbour watered the plastic fern twice and praised me for being so low-maintenance."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
