"""
Public API for the styling system.

This module provides the public functions that developers use to apply
styling to their CLI output. Each function corresponds to a style token.
"""

from typing import Union
from .core import apply_style
from .types import StyleToken
from . import tokens


def heading(text: str) -> str:
    """
    Apply heading style to text (bold cyan).

    Args:
        text: Text to style as a heading

    Returns:
        str: Text styled as a heading (bold cyan)
    """
    return apply_style('heading', text)


def success(text: str) -> str:
    """
    Apply success style to text (green).

    Args:
        text: Text to style as a success message

    Returns:
        str: Text styled as a success message (green)
    """
    return apply_style('success', text)


def warning(text: str) -> str:
    """
    Apply warning style to text (yellow).

    Args:
        text: Text to style as a warning

    Returns:
        str: Text styled as a warning (yellow)
    """
    return apply_style('warning', text)


def error(text: str) -> str:
    """
    Apply error style to text (bold red).

    Args:
        text: Text to style as an error

    Returns:
        str: Text styled as an error (bold red)
    """
    return apply_style('error', text)


def info(text: str) -> str:
    """
    Apply info style to text (blue).

    Args:
        text: Text to style as information

    Returns:
        str: Text styled as information (blue)
    """
    return apply_style('info', text)


def metadata(text: str) -> str:
    """
    Apply metadata style to text (dim gray).

    Args:
        text: Text to style as metadata

    Returns:
        str: Text styled as metadata (dim gray)
    """
    return apply_style('muted', text)


def muted(text: str) -> str:
    """
    Apply muted style to text (dim gray).

    Args:
        text: Text to style as muted text

    Returns:
        str: Text styled as muted (dim gray)
    """
    return apply_style('muted', text)


def highlight(text: str) -> str:
    """
    Apply highlight style to text (underline).

    Args:
        text: Text to style as highlighted

    Returns:
        str: Text styled as highlighted (underline)
    """
    return apply_style('highlight', text)


def command(text: str) -> str:
    """
    Apply command style to text (cyan).

    Args:
        text: Text to style as a command

    Returns:
        str: Text styled as a command (cyan)
    """
    return apply_style('command', text)


def log(text: str) -> str:
    """
    Apply log style to text (dim gray).

    Args:
        text: Text to style as a log message

    Returns:
        str: Text styled as a log message (dim gray)
    """
    return apply_style('log', text)


def prompt(text: str) -> str:
    """
    Apply prompt style to text (blue).

    Args:
        text: Text to style as a prompt

    Returns:
        str: Text styled as a prompt (blue)
    """
    return apply_style('prompt', text)


def interactive(text: str) -> str:
    """
    Apply interactive style to text (bold magenta).

    Args:
        text: Text to style as interactive element

    Returns:
        str: Text styled as interactive element (bold magenta)
    """
    return apply_style('interactive', text)


def separator() -> str:
    """
    Create a styled separator line.

    Returns:
        str: A separator line with appropriate styling
    """
    return apply_style('separator', '-' * 50)


def styled(text: str, token_name: str) -> str:
    """
    Apply a style using a token name.

    Args:
        text: Text to style
        token_name: Name of the token to apply

    Returns:
        str: Text with the specified style applied
    """
    return apply_style(token_name, text)


def apply_token(text: str, token: Union[StyleToken, str]) -> str:
    """
    Apply a style using either a token name or StyleToken object.

    Args:
        text: Text to style
        token: Either a token name string or StyleToken object

    Returns:
        str: Text with the specified style applied
    """
    if isinstance(token, str):
        return apply_style(token, text)
    else:
        # If it's a StyleToken object, use the core engine directly
        from .core import apply_style_token
        return apply_style_token(token, text)


# Convenience function for multiple styles
def multi_styled(text: str, *token_names: str) -> str:
    """
    Apply multiple styles to text (though in practice, only the last one will show).

    Args:
        text: Text to style
        *token_names: Multiple token names to apply (only the last effective one will be visible)

    Returns:
        str: Text with the last style applied
    """
    if not token_names:
        return text

    # In ANSI, only one style can be active at a time, so we apply the last one
    return apply_style(token_names[-1], text)