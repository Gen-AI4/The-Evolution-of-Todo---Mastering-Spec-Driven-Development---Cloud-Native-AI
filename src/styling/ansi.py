"""
ANSI escape code constants for terminal styling.

This module defines ANSI escape codes for various text formatting options
like colors, bold, dim, underline, etc. These codes are used by the
styling system to create visually distinct output in terminals.
"""

# ANSI color codes
COLORS = {
    'black': 30,
    'red': 31,
    'green': 32,
    'yellow': 33,
    'blue': 34,
    'magenta': 35,
    'cyan': 36,
    'white': 37,
    'bright_black': 90,  # Often appears as dark gray
    'bright_red': 91,
    'bright_green': 92,
    'bright_yellow': 93,
    'bright_blue': 94,
    'bright_magenta': 95,
    'bright_cyan': 96,
    'bright_white': 97,
}

# Background color codes
BACKGROUND_COLORS = {
    'black': 40,
    'red': 41,
    'green': 42,
    'yellow': 43,
    'blue': 44,
    'magenta': 45,
    'cyan': 46,
    'white': 47,
    'bright_black': 100,
    'bright_red': 101,
    'bright_green': 102,
    'bright_yellow': 103,
    'bright_blue': 104,
    'bright_magenta': 105,
    'bright_cyan': 106,
    'bright_white': 107,
}

# Formatting codes
FORMATTING = {
    'reset': 0,
    'bold': 1,
    'dim': 2,
    'italic': 3,
    'underline': 4,
    'blink': 5,
    'reverse': 7,
    'strikethrough': 9,
}

# Common combined styles
STYLES = {
    'normal': [FORMATTING['reset']],
    'bold': [FORMATTING['bold']],
    'dim': [FORMATTING['dim']],
    'underline': [FORMATTING['underline']],
    'bold_underline': [FORMATTING['bold'], FORMATTING['underline']],
    'dim_underline': [FORMATTING['dim'], FORMATTING['underline']],
}

# Default style mappings for tokens
DEFAULT_STYLES = {
    'heading': [FORMATTING['bold'], COLORS['cyan']],
    'success': [COLORS['green']],
    'error': [FORMATTING['bold'], COLORS['red']],
    'warning': [COLORS['yellow']],
    'info': [COLORS['blue']],
    'muted': [FORMATTING['dim'], COLORS['bright_black']],
    'highlight': [FORMATTING['underline']],
    'command': [COLORS['cyan']],
    'log': [COLORS['bright_black']],
    'prompt': [COLORS['blue']],
    'interactive': [FORMATTING['bold'], COLORS['magenta']],
    'separator': [COLORS['bright_black']],
}


def format_code(*codes):
    """
    Format ANSI escape codes into a string.

    Args:
        *codes: Variable number of ANSI code integers

    Returns:
        str: ANSI escape code string
    """
    if not codes:
        return f"\033[0m"  # Reset by default
    return f"\033[{';'.join(map(str, codes))}m"


def reset():
    """Return ANSI reset code to restore default formatting."""
    return format_code(FORMATTING['reset'])


# Pre-computed common format strings
RESET = reset()