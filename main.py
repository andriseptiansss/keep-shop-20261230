import os

TEXT = """The Corner Shop — notebooks, pencils, tea, batteries.

DAY ONE - RAIN
Nora shook rain off her coat, little blue notebook in hand. "Drove the night bus thirty years. I remember everything. How much is a refill, and can you keep one for tomorrow?"
"$4.50 exactly," I said. "One under the counter, your name on it."
She nodded, pleased. "Seven sharp, then."

NO RAIN, JUST COLD
Seven sharp, there she was. "You said $4 yesterday."
"Nearly — $4.50," I said, sliding her refill across, name taped on top. "Kept it, like I promised."
"Half price today, then? I'm a regular now."
"Can't do that. But a free pencil, and tomorrow the kettle's on at seven."
She laughed. "Thirty years of nights, nobody had a kettle on for me."

DUSK, TEA READY
Dusk. Pencil behind her ear. "What time do you close, exactly?"
"Nine o'clock," I said, pouring tea. "Kettle was on at seven, like I said."
"I'm retired. Late's allowed." She wrote in her blue book. "Shop keeps its word. Back tomorrow."
"""

def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path)
    print(len(TEXT))

if __name__ == "__main__":
    main()
