import re

import nh3
from django.utils.html import escape, linebreaks


ALLOWED_RICH_TEXT_TAGS = {
    'a', 'blockquote', 'br', 'code', 'em', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'hr', 'li', 'ol', 'p', 'pre', 'strong', 'ul',
}
ALLOWED_RICH_TEXT_ATTRIBUTES = {
    'a': {'href', 'title'},
}
HTML_TAG_PATTERN = re.compile(
    r'<(?:a|blockquote|br|code|em|h[1-6]|hr|li|ol|p|pre|strong|ul)\b',
    re.IGNORECASE,
)


def render_safe_html(value):
    if not HTML_TAG_PATTERN.search(value):
        value = linebreaks(escape(value))
    return nh3.clean(
        value,
        tags=ALLOWED_RICH_TEXT_TAGS,
        attributes=ALLOWED_RICH_TEXT_ATTRIBUTES,
        url_schemes={'http', 'https', 'mailto'},
        clean_content_tags={'script', 'style'},
        link_rel='noopener noreferrer',
    )
