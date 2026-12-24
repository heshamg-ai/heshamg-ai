"""Redraw every picture on my profile:   python build.py

Needs Python 3 and numpy. Colours and how I look are in look.py, the words are in the last lines of each scene.
hero.py   an FDE at work                race.py   the SWE-Opt paper as a race
board.py  my tools on a circuit board   roof.py   Munich on the left, Cairo on the right
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import board
import hero
import race
import roof

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..'))
    for name, scene in (('hero', hero), ('race', race), ('board', board), ('roof', roof)):
        for tail, tall in (('', False), ('-small', True)):
            size = scene.build(os.path.join(out, f'{name}{tail}.svg'), tall)
            print(f'{name}{tail}.svg  {size // 1024} KB')
