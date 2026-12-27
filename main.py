"""Chase & Co sold to Gus the plumber: every letter approved first, 79/100."""
from pathlib import Path

text = """To Gus, who runs a plumbing business with two vans. From Chase & Co, 9% of what we recover, $0 if nothing.
Message: Gus — nineteen customers owe you $6,300 for work already done. Send me the list tonight; I chase every one, polite first, firmer weekly, and you keep fixing pipes. You pay 9% only of what actually lands. Worst case you are exactly where you are now.
Gus, 65 out of 100 so far: Nine percent of what lands, fine. But you want my list tonight, and I want to read every letter first. Do you show me the exact words before any goes out?
I answered: Every word, Gus. First letter to each customer waits for your yes; after that you approve the ladder once — polite, firmer, final — and I only bother you when someone replies or pays. Nothing leaves with your name on it unseen.
Gus, 79 out of 100, sold: Every letter read by me before it goes, and the list stays mine until I say so. Fine, send the ladder and I'll look at the first one."""
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(text + "\n", encoding="utf-8")
