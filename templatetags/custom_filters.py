from django import template
import re

register = template.Library()

@register.filter
def truncate_text(value, limit=100):
    if not value:
        return ""

    value = str(value)

    # Conserver les retours à la ligne
    words = re.findall(r'\S+|\s+', value)

    result = []
    count = 0

    for item in words:
        if item.isspace():
            result.append(item)
        else:
            if count >= int(limit):
                break
            result.append(item)
            count += 1

    if count < len(value.split()):
        result.append("...")

    return "".join(result)