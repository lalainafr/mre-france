from django import template

register = template.Library()

@register.filter
def truncate_words_keep_lines(value, limit=100):
words = value.split()
if len(words) <= limit: return value result=[] count=0 for line in value.splitlines(keepends=True):
    line_words=line.split() if count + len(line_words) <=limit: result.append(line) count +=len(line_words) else:
    remaining=limit - count if remaining> 0:
    result.append(" ".join(line_words[:remaining]))
    result.append("...")
    break

    return "".join(result)