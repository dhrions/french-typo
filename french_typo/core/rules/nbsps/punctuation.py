"""Non-breaking spaces around punctuation and signs: quotes, double
punctuation marks (? ! : ;), isolated math signs."""

import re


def add_quote_nbsp(text):
    """
    Non-breaking space inside French quotes: after « and before » (idempotent:
    an existing &nbsp; is not doubled).

    Single quotes ‹ › (nested quotations) only get one if they are already
    spaced: stuck to the word (‹concept›), they are template markers, not
    quotes (writing-style, 10/12/2026).
    """
    text = re.sub(r'«(?!&nbsp;)\s*', '«&nbsp;', text)
    text = re.sub(r'(?<!&nbsp;)\s*»', '&nbsp;»', text)
    text = re.sub(r'‹\s+', '‹&nbsp;', text)
    text = re.sub(r'\s+›', '&nbsp;›', text)
    return text


def add_double_punctuation_nbsp(text):
    """
    Non-breaking space before the double punctuation marks ? ! : ; when a
    space precedes them. "?!" and "? !" are left untouched.
    """
    # Mask the special cases "?!" and "? !" while the rules run
    text = text.replace('?!', '___QUESTION_EXCLAMATION___')
    text = text.replace('? !', '___QUESTION_ESPACE_EXCLAMATION___')

    text = re.sub(r'\s+\?', '&nbsp;?', text)
    text = re.sub(r'\s+!', '&nbsp;!', text)
    text = re.sub(r'\s+:', '&nbsp;:', text)
    text = re.sub(r'\s+;', '&nbsp;;', text)

    text = text.replace('___QUESTION_EXCLAMATION___', '?!')
    text = text.replace('___QUESTION_ESPACE_EXCLAMATION___', '? !')
    return text


def _replace_math_sign(match, *, sign, source):
    # An AsciiDoc heading marker (« = Title », « == Subtitle »...) is not a
    # math sign: everything before it on the current line is other '='. A
    # fixed-width lookbehind cannot express 1 to 6 heading levels, hence this
    # callback that inspects the line prefix at match time.
    prefix = source[:match.start()]
    line_start = prefix.rfind('\n') + 1
    before_on_line = prefix[line_start:]
    if sign == '=' and re.fullmatch(r'=*', before_on_line):
        return match.group(0)
    return f'{sign}&nbsp;'


def add_math_sign_nbsp(text):
    """
    Non-breaking space after an isolated ± or = (« x = 3 »), except after an
    AsciiDoc heading marker.
    """
    for sign in ['±', '=']:
        pattern = re.compile(rf'{re.escape(sign)}\s+')
        text = pattern.sub(
            lambda m, sign=sign, source=text: _replace_math_sign(m, sign=sign, source=source),
            text,
        )
    return text
