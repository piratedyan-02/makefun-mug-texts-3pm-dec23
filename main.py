import os

TEXT = "3:00 PM. This is your mug. I've been empty since the standup and I'm now just a ceramic paperweight with memories. Refill me before I text the kettle."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
