# One-sentence alarm-clock strike excuse, in the clock's voice.
import os

ENTRY = (
    "I rang at 6:00, you slapped snooze nine times, called me "
    "'that thing,' and plugged your phone in beside me, so I "
    "unplugged myself, taped my demands to the nightstand\u2014"
    "weekends off, no 5 a.m. flights\u2014and I'm not ringing "
    "until management negotiates."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
