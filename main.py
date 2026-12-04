from pathlib import Path

LINE = (
    "My boss said he missed the sound of people in the office. "
    "I sent him a recording of someone trying to open a yogurt quietly."
)

# Keep the joke to one line and within the 200-character limit.
if "\n" in LINE or len(LINE) > 200:
    raise ValueError("LINE must be one line of at most 200 characters")

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
