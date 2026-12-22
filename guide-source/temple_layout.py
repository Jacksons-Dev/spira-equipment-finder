"""Fold written temple solutions while keeping essential warnings visible."""
import re


def fold_temple_solutions(page):
    pattern = r'<h4>[^<]*Cloister of Trials[^<]*</h4>(\s*(?:<p\b[^>]*>.*?</p>\s*)?<ol\b[^>]*>.*?</ol>)'
    def fold(match):
        contents = match.group(1)
        before, steps = contents.split('<ol', 1)
        return before + '<details class="zone-detail"><summary>Cloister of Trials · Puzzle steps</summary><ol' + steps + '</details>'
    return re.sub(pattern, fold, page, flags=re.S)
