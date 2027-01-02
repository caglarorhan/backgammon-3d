#!/usr/bin/env python3
"""Rebuild the VOICE table inside index.html from the recordings in sounds/.

sounds/<high>-<low>.mp3      dice combination clips, e.g. sounds/6-5.mp3
sounds/expressions/<n>.mp3   kahvehane expression clips, numbered as in the
                             expressions list (1 = hit ... 11 = Abbas yolcu);
                             <n>-a.mp3, <n>-b.mp3 ... are alternatives, picked at random
sounds/calls/before-<n>.mp3  pre-game calls, one picked at random as a game starts
sounds/calls/during-<n>.mp3  friendly teasing when a player waits 10 s after rolling
sounds/calls/afterwin-<n>.mp3 the opponent's line after winning a single (non-gammon) game
sounds/calls/afterwinwithgammon-<n>.mp3 the opponent's line after winning a gammon or backgammon
sounds/calls/no-roll-long-time-<n>.mp3 when it is your turn and you have not rolled for 10 s
sounds/calls/no-play-long-time-<n>.mp3 when you rolled but have not played for 10 s (repeats every 10 s)
sounds/calls/closed-<n>.mp3 you are on the bar against a fully closed home board and your turn passes
sounds/calls/hit-<n>.mp3    the opponent hits your checker (in rotation with expression 1)
sounds/calls/dance-<n>.mp3  you are on the bar and your roll cannot enter
sounds/calls/matchlost-<n>.mp3 the opponent has won the whole match (replaces the game-end line)
sounds/calls/texts.json      optional words to show for calls: {"before-1": "..."}

Run from the repo root:  python3 tools/build-voices.py   (needs ffprobe)
"""
import base64, glob, os, re, subprocess

EXPRESSIONS = {1: 'hit', 2: 'marsSmell', 3: 'lucky', 4: 'pray', 5: 'same', 6: 'guests',
               7: 'doors', 8: 'marseille', 9: 'coward', 10: 'wrist', 11: 'abbas'}

import json
TEXTS = json.load(open('sounds/calls/texts.json', encoding='utf-8')) if os.path.exists('sounds/calls/texts.json') else {}

def entry(key, path, text=None):
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                         '-of', 'csv=p=0', path]).decode().strip())
    data = base64.b64encode(open(path, 'rb').read()).decode()
    extra = f",text:{json.dumps(text, ensure_ascii=False)}" if text else ''
    return f"'{key}':{{src:'data:audio/mpeg;base64,{data}',dur:{dur:.2f}{extra}}}"

parts, found = [], []
for path in sorted(glob.glob('sounds/*.mp3')):
    key = os.path.basename(path)[:-4]
    hi, lo = map(int, key.split('-'))
    assert 1 <= lo <= hi <= 6, f'{path}: name it high-low, like 6-5.mp3'
    parts.append(entry(key, path)); found.append(key)
def expr_key(path):
    # "7.mp3" is condition 7; "7-a.mp3", "7-b.mp3" are its alternatives. The number must match exactly,
    # so "11-a.mp3" belongs to 11, never to 1.
    m = re.fullmatch(r'(\d+)(?:-([a-z]))?', os.path.basename(path)[:-4])
    assert m and int(m.group(1)) in EXPRESSIONS, f'{path}: name it <1-11>.mp3 or <1-11>-<letter>.mp3'
    return int(m.group(1)), m.group(2) or ''
for path in sorted(glob.glob('sounds/expressions/*.mp3'), key=expr_key):
    n, alt = expr_key(path)
    parts.append(entry('x:' + EXPRESSIONS[n] + ('#' + alt if alt else ''), path)); found.append(f'{n}{"-" + alt if alt else ""} ({EXPRESSIONS[n]})')
CALLS = {'before': 'b:', 'during': 'd:', 'afterwin': 'w:', 'afterwinwithgammon': 'g:', 'no-roll-long-time': 'r:', 'no-play-long-time': 'p:', 'closed': 'c:', 'hit': 'h:', 'dance': 'n:', 'matchlost': 'm:'}
for path in sorted(glob.glob('sounds/calls/*.mp3')):
    stem = os.path.basename(path)[:-4]
    kind = max((k for k in CALLS if stem.startswith(k + '-')), key=len, default=None)
    assert kind, f'{path}: calls start with one of ' + ', '.join(k + '-' for k in CALLS)
    parts.append(entry(CALLS[kind] + stem, path, TEXTS.get(stem))); found.append(stem)

html = open('index.html').read()
html, n = re.subn(r"const VOICE=\{.*?\};(?=\n)", lambda m: 'const VOICE={' + ','.join(parts) + '};', html, count=1, flags=re.S)
assert n == 1, 'VOICE table not found in index.html'
open('index.html', 'w').write(html)
print('VOICE rebuilt with', len(parts), 'clips:', ', '.join(found))
