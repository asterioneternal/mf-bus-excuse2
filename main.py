from pathlib import Path
LINE = "The mirror was doing my eyeliner, my schedule was 90 seconds down, and reopening these folding doors costs 11 seconds I refuse to spend on someone waving at stop 4 when my manifest clearly says stop 5 - keep the engine warm, pull the cord sooner, and we call it even."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
