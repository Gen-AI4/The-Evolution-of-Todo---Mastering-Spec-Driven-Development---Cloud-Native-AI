"""
Color definitions and utility functions for the styling system.

This module provides color-related utilities and predefined color combinations
that can be used by the styling system to create consistent visual output.
"""

from .ansi import COLORS, BACKGROUND_COLORS, FORMATTING, format_code


def get_color_code(color_name):
    """
    Get the ANSI code for a named color.

    Args:
        color_name (str): Name of the color

    Returns:
        int: ANSI color code
    """
    return COLORS.get(color_name, COLORS['white'])


def get_background_color_code(color_name):
    """
    Get the ANSI code for a named background color.

    Args:
        color_name (str): Name of the background color

    Returns:
        int: ANSI background color code
    """
    return BACKGROUND_COLORS.get(color_name, BACKGROUND_COLORS['black'])


def rgb_to_ansi(r, g, b):
    """
    Convert RGB values to ANSI 256 color code.
    Note: This is a simplified conversion for basic RGB to ANSI.

    Args:
        r (int): Red value (0-255)
        g (int): Green value (0-255)
        b (int): Blue value (0-255)

    Returns:
        str: ANSI color code string
    """
    # Simple conversion to ANSI 256 color space
    if r == g == b:
        # Grayscale
        if r < 8:
            return format_code(232)
        if r > 248:
            return format_code(255)
        return format_code(232 + round((r - 8) / 247 * 23))
    else:
        # Color cube
        r = round(r / 255 * 5)
        g = round(g / 255 * 5)
        b = round(b / 255 * 5)
        return format_code(16 + 36 * r + 6 * g + b)


def apply_color(text, color_name, is_background=False):
    """
    Apply a named color to text.

    Args:
        text (str): Text to colorize
        color_name (str): Name of the color to apply
        is_background (bool): Whether to apply as background color

    Returns:
        str: Colorized text
    """
    if is_background:
        color_code = get_background_color_code(color_name)
    else:
        color_code = get_color_code(color_name)

    return f"{format_code(color_code)}{text}{format_code(FORMATTING['reset'])}"


# Predefined color combinations for common use cases
COLOR_PRESETS = {
    'error': [FORMATTING['bold'], COLORS['red']],
    'success': [COLORS['green']],
    'warning': [COLORS['yellow']],
    'info': [COLORS['blue']],
    'heading': [FORMATTING['bold'], COLORS['cyan']],
    'muted': [FORMATTING['dim'], COLORS['bright_black']],
    'highlight': [FORMATTING['underline'], COLORS['yellow']],
    'debug': [COLORS['bright_black']],
    'critical': [FORMATTING['bold'], FORMATTING['blink'], COLORS['red']],
}