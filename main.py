import os

ENTRY = "hi it's me, your balance. at 2:07 a.m. you bought a sword. a real one. i was saving for rent but sure, let's defend the apartment from knights."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
