"""Reassemble the original studio MP4 without re-encoding. Requires Python 3."""
from pathlib import Path
from hashlib import sha256

folder = Path(__file__).resolve().parent
target = folder / "Red-Thread-Master.mp4"
expected = "5c21fc51ab589a30aef40aaf8fe22fbf6794a1bc14ebcb85bde9993f11a846a6"
parts = [
    ("Red-Thread.mp4.part1", "3b23e318bbdc75dc5ac2688e207eb08404872c24ffe6033004b29f00c18ee4bc"),
    ("Red-Thread.mp4.part2", "d14c8f7705310dff4ac79e32ff9298c2436d9c15cc899edc547f239c3273c609"),
]
master = bytearray()
for name, digest in parts:
    data = (folder / name).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise SystemExit("Damaged file. Restore " + name + " from GitHub.")
    master.extend(data)
if sha256(master).hexdigest() != expected:
    raise SystemExit("Master checksum mismatch.")
if target.exists():
    if sha256(target.read_bytes()).hexdigest() != expected:
        raise SystemExit("A different master exists. Rename it before restoring.")
else:
    with target.open("xb") as stream:
        stream.write(master)
print("Verified", target)
