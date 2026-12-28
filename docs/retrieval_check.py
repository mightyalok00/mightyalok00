"""Run with Python 3.11+ and SQLite FTS5: python retrieval_check.py /path/to/MiniGPT-Nexus"""
import os
import runpy
import sys
import tempfile
from pathlib import Path

# Fictional company handbook. Each fact starts 200 characters into one
# 900-character block so the application’s 150-character overlap can't leak it.
facts = [
    "Returns must reach the warehouse within fourteen days.",
    "The delivery cutoff for rural orders is Thursday.",
    "The annual membership fee is ninety rupees.",
    "The support desk opens at eight in the morning.",
    "Expedited parcels travel by rail on Mondays.",
    "The warranty period for cameras is six months.",
    "The loyalty programme awards double points on Saturdays.",
    "A gift voucher expires after sixty days.",
]
# Expected evidence is the 1-based excerpt containing the fact. None = absent.
queries = [
    ("When is the rural delivery cutoff?", 2),
    ("How much is the membership fee?", 3),
    ("What is the warranty period for cameras?", 6),
    ("When does a gift voucher expire?", 8),
    ("Where do returns go?", 1),
    ("When does the support desk open?", 4),
    ("How are expedited parcels sent?", 5),
    ("When do loyalty points double?", 7),
    ("How long do I have to send something back?", 1),
    ("How much does it cost to join?", 3),
    ("When can I contact customer service?", 4),
    ("When does the guarantee end?", 6),
    ("What is the CEO salary?", None),
    ("Who provides health insurance?", None),
    ("What is the warranty period for bicycles?", None),
    ("Where is the support desk located?", None),
]

def main(repo):
    with tempfile.TemporaryDirectory() as d:
        os.environ["MINIGPT_TEST"] = "1"
        os.environ["NEXUS_TEST_LIBRARY"] = str(Path(d) / "test.sqlite3")
        lib = runpy.run_path(str(repo / "nexus/assistant/library.py"))
        raw = "".join((" " * 200 + fact).ljust(900) for fact in facts)
        lib["index"]("handbook.txt", raw.encode())
        top1 = top3 = empty = 0
        for q, gold in queries:
            body, _ = lib["retrieve"](q, "handbook.txt")
            ids = [int(s.split()[1]) for s in body.splitlines() if s.startswith("Excerpt ")]
            if gold is None:
                empty += int(not ids)
            else:
                top1 += int(ids[:1] == [gold])
                top3 += int(gold in ids[:3])
            print(q, "expected", gold, "returned", ids)
        total = sum(gold is not None for _, gold in queries)
        print(f"Hit@1 {top1}/{total}, Hit@3 {top3}/{total}, no results for absent topics {empty}/{len(queries)-total}")

if __name__ == "__main__":
    main(Path(sys.argv[1]))
