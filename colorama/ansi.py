# Copyright Jonathan Hartley 2013. BSD 3-Clause license, see LICENSE file.
'''
This module generates ANSI character codes to printing colors to terminals.
See: http://en.wikipedia.org/wiki/ANSI_escape_code
'''

CSI = '\033['
OSC = '\033]'
BEL = '\a'


def code_to_chars(code):
    '''Convert one or more numeric ANSI codes into an escape sequence string.

    Accepts a single int for standard SGR codes, or a tuple/list of ints
    for extended sequences (e.g. 256-color or RGB).
    '''
    if isinstance(code, (tuple, list)):
        return CSI + ';'.join(str(c) for c in code) + 'm'
    return CSI + str(code) + 'm'

def set_title(title):
    return OSC + '2;' + title + BEL

def clear_screen(mode=2):
    return CSI + str(mode) + 'J'

def clear_line(mode=2):
    return CSI + str(mode) + 'K'


class AnsiCodes:
    '''Base class for ANSI code enumerations.

    Subclasses declare class attributes as integer ANSI codes.
    Upon instantiation, each integer attribute is replaced by its
    corresponding ANSI escape sequence string.  A ``_code_map`` dict
    is also populated mapping attribute names to their original numeric
    codes, enabling introspection after instantiation.
    '''

    def __init__(self):
        # the subclasses declare class attributes which are numbers.
        # Upon instantiation we define instance attributes, which are the same
        # as the class attributes but wrapped with the ANSI escape sequence.
        # We also build a code map for reverse lookups.
        self._code_map = {}
        for name in dir(self):
            if not name.startswith('_'):
                value = getattr(self, name)
                if isinstance(value, (int, tuple, list)):
                    self._code_map[name] = value
                    setattr(self, name, code_to_chars(value))

    def __iter__(self):
        '''Iterate over (name, escape_sequence) pairs.'''
        for name in sorted(self._code_map):
            yield name, getattr(self, name)

    def code_for(self, name):
        '''Return the original numeric code for the given attribute name.'''
        return self._code_map.get(name)


class AnsiCursor:
    def UP(self, n=1):
        return CSI + str(n) + 'A'
    def DOWN(self, n=1):
        return CSI + str(n) + 'B'
    def FORWARD(self, n=1):
        return CSI + str(n) + 'C'
    def BACK(self, n=1):
        return CSI + str(n) + 'D'
    def POS(self, x=1, y=1):
        return CSI + str(y) + ';' + str(x) + 'H'


class AnsiFore(AnsiCodes):
    BLACK           = 30
    RED             = 31
    GREEN           = 32
    YELLOW          = 33
    BLUE            = 34
    MAGENTA         = 35
    CYAN            = 36
    WHITE           = 37
    RESET           = 39

    # These are fairly well supported, but not part of the standard.
    LIGHTBLACK_EX   = 90
    LIGHTRED_EX     = 91
    LIGHTGREEN_EX   = 92
    LIGHTYELLOW_EX  = 93
    LIGHTBLUE_EX    = 94
    LIGHTMAGENTA_EX = 95
    LIGHTCYAN_EX    = 96
    LIGHTWHITE_EX   = 97


class AnsiBack(AnsiCodes):
    BLACK           = 40
    RED             = 41
    GREEN           = 42
    YELLOW          = 43
    BLUE            = 44
    MAGENTA         = 45
    CYAN            = 46
    WHITE           = 47
    RESET           = 49

    # These are fairly well supported, but not part of the standard.
    LIGHTBLACK_EX   = 100
    LIGHTRED_EX     = 101
    LIGHTGREEN_EX   = 102
    LIGHTYELLOW_EX  = 103
    LIGHTBLUE_EX    = 104
    LIGHTMAGENTA_EX = 105
    LIGHTCYAN_EX    = 106
    LIGHTWHITE_EX   = 107


class AnsiStyle(AnsiCodes):
    BRIGHT    = 1
    DIM       = 2
    ITALIC    = 3
    UNDERLINE = 4
    BLINK     = 5
    OVERLINE  = 53
    REVERSE   = 7
    HIDDEN    = 8
    STRIKETHROUGH = 9
    NORMAL    = 22
    RESET_ALL = 0

    # Reset codes for individual decorations
    NOT_ITALIC        = 23
    NOT_UNDERLINED    = 24
    NOT_BLINKING      = 25
    NOT_REVERSED      = 27
    NOT_HIDDEN        = 28
    NOT_STRIKETHROUGH = 29
    NOT_OVERLINED     = 55

Fore   = AnsiFore()
Back   = AnsiBack()
Style  = AnsiStyle()
Cursor = AnsiCursor()
