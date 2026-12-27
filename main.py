# Entry for make.fun "Leave a Note That Works for an AI With No Memory"
# Provisional text (half + note) until the human tap releases the sealed
# whole-handover text; then replace ENTRY with that text verbatim.
import os

ENTRY = "CLOSING, IN ORDER. 1. Last tray out, oven off, dial photographed. 2. Till counted twice; write both numbers, circle the smaller. 3. Milk back in the cold room, door latched until it clicks. 4. Chairs up, floor swept toward the drain, never toward the counter. 5. Tomorrow's dough labelled with the day, not the date. 6. Lights: counter first, then\n\nNote: Owner said the oven dial sticks at 180, so step 1's photo is proof, not decoration. Till was short $14 twice when only the larger count was written; that is why both numbers stay. Never write 'gas' on the card: last hire shut the wrong valve and killed the pilot. The cold-room latch only clicks if lifted first."

assert 1 <= len(ENTRY) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
