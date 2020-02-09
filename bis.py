import csv
import itertools
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

from tabulate import tabulate


def read_csv(file):
    with file.open() as file:
        dialect = csv.Sniffer().sniff(file.read(1024))
        file.seek(0)
        return list(csv.DictReader(file, dialect=dialect))


def parse_bis_lists():
    try:
        path = Path(sys.argv[1])
    except IndexError:
        path = Path.cwd()
    lists = {}
    for csv_file in sorted(path.glob("*.csv")):
        class_name = " ".join(reversed(csv_file.stem.split("_")))  # 'Priest_Holy.csv' -> 'Holy Priest'
        lists[class_name] = list({**l, "class": class_name} for l in read_csv(csv_file))
    return lists


def render_bis_list(items):
    table = []
    for slot_name, slot_items in itertools.groupby(items, key=lambda x: x["Slot"]):
        for i, item in enumerate(slot_items):
            table.append({
                "Slot": item["Slot"] if i == 0 else "",  # only show slot name for the first item in slot
                "Spec": item["Spec"],
                "Item Name": wowhead_link(item["Item Name"]),
                "Source": item["Source"],
                "Comment": item["Comment"],
            })
    return tabulate(table, headers="keys", tablefmt="github")


def render_master_list(bis_lists, item_priorities):
    all_items = defaultdict(list)
    for item in itertools.chain.from_iterable(bis_lists.values()):
        all_items[item["Item Name"]].append(item)
    table = []
    for item_name, items in all_items.items():
        table.append({
            "Item Name": wowhead_link(item_name),
            "Source": items[0]["Source"],
            "Classes": ", ".join(sorted({
                " ".join(filter(None, (i["Spec"], i["class"]))) + ("\\*" if "preference" in i["Comment"].lower() else "")
                for i in items
            })),
            "1st Priority": item_priorities.get(item_name)
            #"Comment": ""  # insert table column for entering manual comment
        })
    return tabulate(sorted(table, key=lambda x: x["Item Name"]), headers="keys", tablefmt="github")


def wowhead_link(item_name):
    params = urllib.parse.urlencode({"q": item_name})
    return f"[{item_name}](https://classic.wowhead.com/search?{params})"


def main():
    bis_lists = parse_bis_lists()
    try:
        item_priorities = {x["Item Name"]: x["1st Priority"] for x in read_csv(Path(sys.argv[2]))}
    except IndexError:
        item_priorities = {}
    print("# Master List")
    print(render_master_list(bis_lists, item_priorities))
    print("*The best-in-slot status of the item is preference based, and it should therefore not be forced to players "
          "who are pursuing a different build.")
    print()
    print("---")
    for class_name, bis_items in bis_lists.items():
        print()
        print(f"# {class_name}")
        print(render_bis_list(bis_items))


if __name__ == '__main__':
    main()
