import os
import re

from django import template
from django.conf import settings
from django.contrib.staticfiles import finders
from django.templatetags.static import static as static_url
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag
def static_v(path):
    """Like {% static %}, but in DEBUG appends a ?v=<mtime> cache-buster so an
    edited CSS/JS file is refetched on the next reload instead of being served
    stale from the browser cache. No-op in production — those assets are already
    content-hashed by ManifestStaticFilesStorage, so the URL is left untouched."""
    url = static_url(path)
    if settings.DEBUG:
        abs_path = finders.find(path)
        if abs_path and os.path.exists(abs_path):
            stamp = int(os.path.getmtime(abs_path))
            url = f"{url}{'&' if '?' in url else '?'}v={stamp}"
    return url


@register.filter
def highlight(text, q):
    """Wrap case-insensitive matches of `q` within `text` in <mark>."""
    text = str(text)
    if not q:
        return text
    try:
        pattern = re.compile("(" + re.escape(str(q)) + ")", re.IGNORECASE)
    except re.error:
        return text
    parts = pattern.split(text)
    out = "".join(
        f"<mark>{escape(p)}</mark>" if i % 2 else escape(p) for i, p in enumerate(parts)
    )
    return mark_safe(out)


def _pk(text):
    """Escape `text`, wrapping , . ; : in <span class="pk"> so the CSS can pull
    them in: at the crux lead's 800 weight the font sets them visibly apart."""
    return "".join(
        f'<span class="pk">{p}</span>' if i % 2 else escape(p)
        for i, p in enumerate(re.split(r"([,.;:])", text))
    )


@register.filter
def lead_hl(text, phrase):
    """Wrap the first occurrence of `phrase` within `text` in <span class="hl">."""
    text = str(text)
    idx = text.lower().find(str(phrase).lower()) if phrase else -1
    if idx < 0:
        return mark_safe(_pk(text))
    before, mid, after = (
        text[:idx],
        text[idx : idx + len(phrase)],
        text[idx + len(phrase) :],
    )
    return mark_safe(f'{_pk(before)}<span class="hl">{_pk(mid)}</span>{_pk(after)}')


@register.filter
def dictget(mapping, key):
    """Look up a dict by a (possibly non-string) key — templates can't do d[var]."""
    if isinstance(mapping, dict):
        return mapping.get(str(key), "")
    return ""


@register.filter
def amp_nbsp(text):
    """Bind "&" to the word after it, so a wrapping title never strands it
    alone on a line ("Loneliness / & / Community"), and make hyphens
    non-breaking so "Phase-Out" never splits into "Phase-" / "Out"."""
    return re.sub(r"(?<=\w)-(?=\w)", "\u2011", str(text).replace(" & ", " &\u00a0"))


@register.filter
def name_list(names):
    """Proponents joined by " · ", breaking only between names: a name up to 32
    characters never splits ("Andrej / Karpathy"), and the dot stays with the
    name before it. A longer name (an organization) may wrap, so a phone
    column cannot overflow."""
    return " · ".join(n.replace(" ", " ") if len(n) <= 32 else n for n in names)


@register.filter
def punct_pk(text):
    """The poster title: , . ; : pulled in, line breaks left to the browser
    (binding "&" there costs the poster a third title line)."""
    return mark_safe(_pk(str(text)))


@register.filter
def title_pk(text):
    """A share-card title: amp_nbsp, then , . ; : wrapped in <span class="pk"> so
    the card CSS can pull them in at the heavy title weight. After a
    short opening word the "&" binds back instead ("AI & / Copyright", never
    "AI / & Copyright")."""
    s = re.sub(r"^(\w{1,3}) & ", "\\1\u00a0& ", str(text))
    return mark_safe(_pk(amp_nbsp(s)))


@register.filter
def nbhy(text):
    """Glance text: a short compound ("low-income", "1-in-100-year") gets
    non-breaking hyphens so a phone never splits it across lines, and a number
    range ("2003\u20132019") never breaks at its en dash. Compounds over 16
    characters keep the break, so a narrow column cannot overflow."""
    s = re.sub(
        r"(?<![\w-])\w+(?:-\w+)+(?![\w-])",
        lambda m: (
            m.group().replace("-", "\u2011") if len(m.group()) <= 16 else m.group()
        ),
        str(text),
    )
    return re.sub(r"(?<=\d)\u2013(?=\d)", "\u2060\u2013\u2060", s)


@register.filter
def num(text):
    """A displayed number: a hyphen used as a minus becomes a true minus,
    then caret exponents become superscripts (sup_exp)."""
    from topics.models import minus_sign

    return sup_exp(minus_sign(text))


@register.filter
def sup_exp(text):
    """Render caret exponents as real superscripts: 10^26 -> 10<sup>26</sup>.

    Compute thresholds are written in the source JSON as ASCII (`10^26`) so the
    content stays plain text and greppable; typing `10²⁶` into the data would
    break that register and can't be searched. The transform belongs here, at
    the display edge — a reader should not have to parse a caret.
    """
    s = re.sub(r"(?<=\d) (?=°[CF]\b)", "\u00a0", str(text))  # 1.5 °C never splits
    if "^" not in s:
        return escape(s)
    out, last = [], 0
    for m in re.finditer(r"\^(-?\d+)", s):
        out.append(escape(s[last : m.start()]))
        out.append(f"<sup>{escape(m.group(1))}</sup>")
        last = m.end()
    out.append(escape(s[last:]))
    return mark_safe("".join(out))
