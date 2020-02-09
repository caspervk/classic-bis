from functools import lru_cache
from pathlib import Path

import requests


def get_item_name(line: str, start):
    lline = line[start+1:]
    stop = lline.find(";")
    return lline[:stop]


@lru_cache(maxsize=None)
def get_id(item_name):
    result = requests.get("https://classic.wowhead.com/search/suggestions-template", params={"q": item_name})
    return next(
        r["id"]
        for r in result.json()["results"]
        if r["typeName"] == "Item"
    )


def find_nth(haystack, needle, n):
    start = haystack.find(needle)
    while start >= 0 and n > 1:
        start = haystack.find(needle, start+len(needle))
        n -= 1
    return start


if __name__ == '__main__':
    for csv_file in sorted(Path.cwd().glob("*.csv")):
        #Path(csv_file.name + "__new__").unlink()
        with csv_file.open() as file, open(csv_file.name + "__new__", "w") as new_file:
            new_file.write("Slot;Spec;Item ID;Item Name;Source;Comment\n")
            for i, line in enumerate(file.readlines()):
                if i == 0:
                    continue
                stop = find_nth(line, ";", 2)
                item_name = get_item_name(line, stop)
                print(item_name, end=": ")
                try:
                    item_id = get_id(item_name)
                except StopIteration:
                    item_id = input("> ")
                print(item_id)
                new_file.write(line[:stop] + f";{item_id}" + line[stop:])
        csv_file.unlink()
        Path(csv_file.name + "__new__").rename(csv_file.name)
