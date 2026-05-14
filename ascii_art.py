#!/usr/bin/env python3
"""ASCII Art Generator — renders text as big block letters in multiple styles."""

import sys

# 5-row tall block font, each character is 5 columns wide + 1 space separator
BLOCK_FONT = {
    'A': ['  #  ', ' # # ', '#####', '#   #', '#   #'],
    'B': ['#### ', '#   #', '#### ', '#   #', '#### '],
    'C': [' ####', '#    ', '#    ', '#    ', ' ####'],
    'D': ['#### ', '#   #', '#   #', '#   #', '#### '],
    'E': ['#####', '#    ', '#### ', '#    ', '#####'],
    'F': ['#####', '#    ', '#### ', '#    ', '#    '],
    'G': [' ####', '#    ', '# ###', '#   #', ' ####'],
    'H': ['#   #', '#   #', '#####', '#   #', '#   #'],
    'I': ['#####', '  #  ', '  #  ', '  #  ', '#####'],
    'J': ['#####', '    #', '    #', '#   #', ' ### '],
    'K': ['#   #', '#  # ', '###  ', '#  # ', '#   #'],
    'L': ['#    ', '#    ', '#    ', '#    ', '#####'],
    'M': ['#   #', '## ##', '# # #', '#   #', '#   #'],
    'N': ['#   #', '##  #', '# # #', '#  ##', '#   #'],
    'O': [' ### ', '#   #', '#   #', '#   #', ' ### '],
    'P': ['#### ', '#   #', '#### ', '#    ', '#    '],
    'Q': [' ### ', '#   #', '# # #', '#  # ', ' ## #'],
    'R': ['#### ', '#   #', '#### ', '#  # ', '#   #'],
    'S': [' ####', '#    ', ' ### ', '    #', '#### '],
    'T': ['#####', '  #  ', '  #  ', '  #  ', '  #  '],
    'U': ['#   #', '#   #', '#   #', '#   #', ' ### '],
    'V': ['#   #', '#   #', '#   #', ' # # ', '  #  '],
    'W': ['#   #', '#   #', '# # #', '## ##', '#   #'],
    'X': ['#   #', ' # # ', '  #  ', ' # # ', '#   #'],
    'Y': ['#   #', ' # # ', '  #  ', '  #  ', '  #  '],
    'Z': ['#####', '   # ', '  #  ', ' #   ', '#####'],
    '0': [' ### ', '#  ##', '# # #', '##  #', ' ### '],
    '1': ['  #  ', ' ##  ', '  #  ', '  #  ', '#####'],
    '2': [' ### ', '#   #', '  ## ', ' #   ', '#####'],
    '3': ['#### ', '    #', ' ### ', '    #', '#### '],
    '4': ['#   #', '#   #', '#####', '    #', '    #'],
    '5': ['#####', '#    ', '#### ', '    #', '#### '],
    '6': [' ### ', '#    ', '#### ', '#   #', ' ### '],
    '7': ['#####', '   # ', '  #  ', ' #   ', '#    '],
    '8': [' ### ', '#   #', ' ### ', '#   #', ' ### '],
    '9': [' ### ', '#   #', ' ####', '    #', ' ### '],
    '!': ['  #  ', '  #  ', '  #  ', '     ', '  #  '],
    '?': [' ### ', '#   #', '  ## ', '     ', '  #  '],
    '.': ['     ', '     ', '     ', '     ', '  #  '],
    ',': ['     ', '     ', '     ', '  #  ', ' #   '],
    '-': ['     ', '     ', '#####', '     ', '     '],
    '+': ['  #  ', '  #  ', '#####', '  #  ', '  #  '],
    ' ': ['     ', '     ', '     ', '     ', '     '],
}

STYLES = {
    'block':   ('#', ' '),
    'dots':    ('●', '·'),
    'stars':   ('★', ' '),
    'hash':    ('█', ' '),
    'outline': ('@', '.'),
    'light':   ('+', ' '),
}

COLORS = {
    'red':     '\033[91m',
    'green':   '\033[92m',
    'yellow':  '\033[93m',
    'blue':    '\033[94m',
    'magenta': '\033[95m',
    'cyan':    '\033[96m',
    'white':   '\033[97m',
    'none':    '',
}
RESET = '\033[0m'


def render(text: str, fill: str = '#', empty: str = ' ', color: str = '') -> str:
    text = text.upper()
    rows = [''] * 5
    for char in text:
        glyph = BLOCK_FONT.get(char, BLOCK_FONT[' '])
        for i, row in enumerate(glyph):
            rows[i] += row.replace('#', fill).replace(' ', empty) + ' '
    reset = RESET if color else ''
    return '\n'.join(color + row.rstrip() + reset for row in rows)


def interactive():
    print("\n  ASCII Art Generator")
    print("  " + "─" * 30)

    styles_list = list(STYLES.keys())
    colors_list = list(COLORS.keys())

    print("\n  Styles:  " + "  ".join(f"{i+1}:{s}" for i, s in enumerate(styles_list)))
    print("  Colors:  " + "  ".join(f"{i+1}:{c}" for i, c in enumerate(colors_list)))
    print()

    while True:
        text = input("  Text (or 'q' to quit): ").strip()
        if text.lower() in ('q', 'quit', 'exit'):
            print()
            break
        if not text:
            continue

        style_input = input(f"  Style [1-{len(styles_list)}, default=1]: ").strip() or '1'
        color_input = input(f"  Color [1-{len(colors_list)}, default=8=none]: ").strip() or '8'

        try:
            fill, empty = STYLES[styles_list[int(style_input) - 1]]
        except (ValueError, IndexError):
            fill, empty = '#', ' '

        try:
            color_name = colors_list[int(color_input) - 1]
            color = COLORS[color_name]
        except (ValueError, IndexError):
            color = ''

        print()
        print(render(text, fill, empty, color))
        print()


def cli():
    """ascii_art.py [TEXT] [--style STYLE] [--color COLOR]"""
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        print(__doc__)
        print(f"\n  Styles: {', '.join(STYLES)}")
        print(f"  Colors: {', '.join(COLORS)}")
        print("\n  Example: python ascii_art.py HELLO --style dots --color cyan")
        print("  Run with no args for interactive mode.")
        return

    style_name = 'block'
    color_name = 'none'
    words = []

    i = 0
    while i < len(args):
        if args[i] == '--style' and i + 1 < len(args):
            style_name = args[i + 1]
            i += 2
        elif args[i] == '--color' and i + 1 < len(args):
            color_name = args[i + 1]
            i += 2
        else:
            words.append(args[i])
            i += 1

    text = ' '.join(words)
    fill, empty = STYLES.get(style_name, STYLES['block'])
    color = COLORS.get(color_name, '')
    print()
    print(render(text, fill, empty, color))
    print()


if __name__ == '__main__':
    if len(sys.argv) == 1:
        interactive()
    else:
        cli()
