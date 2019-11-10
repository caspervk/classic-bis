import csv
import itertools
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

from tabulate import tabulate


def parse_bis_lists():
    try:
        path = Path(sys.argv[1])
    except IndexError:
        path = Path.cwd()
    lists = {}
    for csv_file in sorted(path.glob("*.csv")):
        class_name = " ".join(reversed(csv_file.stem.split("_")))  # 'Priest_Holy.csv' -> 'Holy Priest'
        with csv_file.open() as file:
            dialect = csv.Sniffer().sniff(file.read(1024))
            file.seek(0)
            reader = csv.DictReader(file, dialect=dialect)
            lists[class_name] = list({**l, "class": class_name} for l in reader)
    return lists


def render_bis_list(items):
    table = []
    for slot_name, slot_items in itertools.groupby(items, key=lambda x: x["Slot"]):
        for i, item in enumerate(slot_items):
            table.append({
                "Slot": item["Slot"] if i == 0 else "",  # only show slot name for the first item in slot
                "Spec": item["Spec"],
                "Item Name": wowhead_link(item["Item Name"]),
                "Source": " - ".join(filter(None, (item["Source"], item["Location"]))),
                "Comment": item["Comment"],
            })
    return tabulate(table, headers="keys", tablefmt="github")


def render_master_list(bis_lists):
    all_items = defaultdict(list)
    for item in itertools.chain.from_iterable(bis_lists.values()):
        all_items[item["Item Name"]].append(item)
    table = []
    for item_name, items in all_items.items():
        table.append({
            "Item Name": wowhead_link(item_name),
            "Source": " - ".join(filter(None, (items[0]["Location"], items[0]["Source"]))),
            "Classes": ", ".join(sorted({" ".join(filter(None, (i["Spec"], i["class"]))) for i in items})),
            #"Comment": ""  # insert table column for entering manual comment
        })
    return tabulate(sorted(table, key=lambda x: x["Item Name"]), headers="keys", tablefmt="github")


def wowhead_link(item_name):
    params = urllib.parse.urlencode({"q": item_name})
    return f"[{item_name}](https://classic.wowhead.com/search?{params})"


def main():
    bis_lists = parse_bis_lists()
    print("# Master List")
    print(render_master_list(bis_lists))
    print("---")
    for class_name, bis_items in bis_lists.items():
        print()
        print(f"# {class_name}")
        print(render_bis_list(bis_items))


if __name__ == '__main__':
    main()
