import itertools

from ..parse import BiSLists, PriorityList


def render(bis_lists: BiSLists, item_priorities: PriorityList):
    for item_id, priority in item_priorities.items():
        print(f'MediBiS:BISitem("{item_id}", "{priority}", "Priority:", "")')

    for item in itertools.chain.from_iterable(bis_lists.values()):
        try:
            spec, klass = item["class"].split()  # 'Holy Priest' -> 'Holy', 'Priest'
        except ValueError:
            spec, klass = "", item["class"]
        print(f'MediBiS:BISitem("{item["Item ID"]}", "{klass}", "{" ".join((item["Spec"], spec))}", "{item["Comment"]}")')
