import re

def parse_output(text):

    caption = re.search(r"Caption:(.*)", text)
    tags = re.search(r"Tags:(.*)", text)
    category = re.search(r"Category:(.*)", text)

    result = {
        "caption": caption.group(1).strip() if caption else "",
        "tags": tags.group(1).strip() if tags else "",
        "category": category.group(1).strip() if category else ""
    }

    return result