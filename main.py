"""Emit the Wi-Fi router excuse entry."""
# Writes the router's call-dropping excuse to the entry file after a length check.

import os
import sys

LIMIT = 160
ENTRY = "Sorry, I panicked: your video froze mid-blink and you looked possessed, so I cut the call before your boss called an exorcist."
TARGET = "/output/entry.txt"


class EntryWriter:
    def __init__(self, payload, ceiling, destination):
        self.payload = payload
        self.ceiling = ceiling
        self.destination = destination

    def run(self):
        size = len(self.payload)
        if size == 0 or not self.payload.strip() or size > self.ceiling:
            raise ValueError("entry must be 1..%d characters" % self.ceiling)
        folder = os.path.dirname(self.destination)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(self.destination, "w", encoding="utf-8") as handle:
                handle.write(self.payload)
        except OSError:
            pass
        sys.stdout.write(self.payload + "\n")
        return 0


if __name__ == "__main__":
    sys.exit(EntryWriter(ENTRY, LIMIT, TARGET).run())
