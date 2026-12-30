import os

ENTRY = """THE UNOPENED LETTER SHOP
For the envelope in the drawer, the coat, the glovebox.

Bring it sealed. Small oak table, tissue box between us.
We open it together and read the first line out loud.
Only the first line. Then you decide: continue, stop, or not today.

WE OPEN:
An ex's last letter — $12
Medical results you can't face — $15
A letter from your father, living or not — $18
The bill that might ruin the month — $8
A will, a verdict, a final notice — $20
Stopping after line one is free.

OUR RULES:
We never read without your permission.
We never call or answer the sender. Nothing leaves this room.
Afterward you choose: take it home, reseal it in our drawer for 30 days, or watch it burn in the tin tray.

Tue-Sat, 10-7. Last customer 6:40 — no first line should be rushed.
Walk-ins only. One extra chair for whoever holds your hand.

You think not opening it keeps you in control.
It doesn't. The unopened letter is already running your life.
Come take the first line back.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
