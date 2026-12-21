import os
OPENING = "I'm outside. Been here since 8:40. "
MIDDLE = "Your neighbor has waved twice. "
CLOSING = "Third wave, I tell him you don't love me."
def emit_dad_text():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as target:
        target.write(OPENING + MIDDLE + CLOSING)
if __name__ == "__main__":
    emit_dad_text()
