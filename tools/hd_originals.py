"""Check the HD copies (name@2.webp) against the pictures of the installed game.

The mod shows a copy only while the game's file has the size recorded in hd_originals.json.
  python tools/hd_originals.py --game-root GAME            report new, outdated and orphaned copies
  python tools/hd_originals.py --game-root GAME --write    record copies that are not in the list yet
  ... --accept NAME [NAME ...]                             record copies remade from the current pictures
--write never touches a recorded picture: an outdated copy has to be remade and accepted by name.
"""
import argparse
import json
import pickle
import zlib
from pathlib import Path

MOD = Path(__file__).resolve().parents[1] / "mods/lssb_visual_quality/game"
TABLE = MOD / "lssb_visual_quality/hd_originals.json"


def sizes(game):
    result = {}
    # The engine looks through the archives in the reverse order of their names; the first match wins.
    for archive in sorted(game.glob("*.rpa"), reverse=True):
        if archive.name.startswith("zzzzzz_lssb_"):
            continue
        with archive.open("rb") as source:
            header = source.readline().split()
            if not header or header[0] != b"RPA-3.0":
                raise ValueError("not an RPA-3.0 archive: " + archive.name)
            key = int(header[2], 16)
            source.seek(int(header[1], 16))
            index = pickle.loads(zlib.decompress(source.read()))
        for name, parts in index.items():
            result.setdefault(name, sum((part[1] ^ key) + (len(part[2] or b"") if len(part) > 2 else 0) for part in parts))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--game-root", type=Path, required=True)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--accept", nargs="+", default=[], metavar="NAME")
    options = parser.parse_args()
    game = sizes(options.game_root / "game")
    table = json.loads(TABLE.read_text(encoding="utf-8")) if TABLE.exists() else {}
    copies = {path.relative_to(MOD).as_posix().replace("@2.", ".") for path in MOD.rglob("*@2.*")}
    # Where the mod replaces the picture itself as well, the game's own one is never shown.
    copies = {name for name in copies if not (MOD / name).exists()}
    orphaned = sorted(copies - set(game))
    new = sorted((copies & set(game)) - set(table))
    outdated = sorted(name for name, size in table.items() if name in game and game[name] != size and name not in options.accept)
    unknown = sorted(set(options.accept) - copies)
    if unknown:
        parser.error("no HD copy of: " + ", ".join(unknown))
    updated = {name: size for name, size in table.items() if name in copies}
    updated.update({name: game[name] for name in options.accept if name in game})
    if options.write:
        updated.update({name: game[name] for name in new})
    if options.write or options.accept:
        TABLE.write_text(json.dumps(dict(sorted(updated.items())), indent=0) + "\n", encoding="utf-8", newline="\n")
    print(f"copies {len(copies)}, recorded {len(updated)}, new {len(new)}, outdated {len(outdated)}, no original in the game {len(orphaned)}")
    for title, names in (("new", new), ("outdated", outdated), ("no original", orphaned)):
        for name in names:
            print(f"  {title}: {name}")
    return 1 if outdated or (new and not options.write) else 0


if __name__ == "__main__":
    raise SystemExit(main())
