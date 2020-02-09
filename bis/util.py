import urllib.parse


def wowhead_link(item_name: str, item_id: str = None):
    if item_id is None:
        return f"[{item_name}](https://classic.wowhead.com/search?{urllib.parse.urlencode({'q': item_name})})"
    return f"[{item_name}](https://classic.wowhead.com/item={item_id})"
