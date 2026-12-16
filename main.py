import os

LINE = "hey, it's your balance. 2:07 a.m. you bought a sword. rent was RIGHT there, but sure — defend the apartment, knight."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
