def money(amount):
    return f"{int(amount):,}".replace(",", ".") + "đ"

def normalize(name):
    return " ".join(str(name).split()).casefold()

def _is_category(item):
    return isinstance(item, tuple) and len(item) == 2 and isinstance(item[1], list)

def category_total(category):
    total = 0
    for item in category[1]:
        total += category_total(item) if _is_category(item) else item
    return total

def report_lines(category, level=0):
    lines = [f'{"  " * level}{category[0]}: {money(category_total(category))}']
    for item in category[1]:
        if _is_category(item):
            lines.extend(report_lines(item, level + 1))
    return lines

def find_path(category, name):
    if normalize(category[0]) == normalize(name):
        return str(category[0])
    for item in category[1]:
        if _is_category(item):
            found = find_path(item, name)
            if found is not None:
                return f"{category[0]} > {found}"
    return None

def category_report(category):
    return "\n".join(report_lines(category))
