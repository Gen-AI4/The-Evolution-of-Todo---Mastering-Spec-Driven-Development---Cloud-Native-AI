"""
Core styling engine for the CLI styling system.

This module provides the main styling engine that coordinates all styling
operations, manages themes, and applies styles based on tokens.
"""

from typing import Dict, Optional, Union, List
from .types import StyleToken, ThemeConfig, StylingContext
from .renderer import render_text, render_plain
from .context import get_current_context, detect_styling_context
from . import tokens


class StylingEngine:
    """
    The main styling engine that coordinates all styling operations.
    """

    def __init__(self, theme: ThemeConfig = None, context: StylingContext = None):
        """
        Initialize the styling engine.

        Args:
            theme: Optional theme to use (defaults to default theme)
            context: Optional context to use (defaults to detected context)
        """
        self.context = context or detect_styling_context()
        self.theme = theme or tokens.DEFAULT_THEME
        if self.context.currentTheme:
            self.theme = self.context.currentTheme

    def apply_style(self, token_name: str, text: str) -> str:
        """
        Apply a style to text using a token name.

        Args:
            token_name: Name of the style token to apply (e.g., 'heading', 'success')
            text: Text to style

        Returns:
            str: The styled text
        """
        # Check if the token exists in the current theme
        if token_name in self.theme.tokens:
            token = self.theme.tokens[token_name]
            return render_text(text, token, self.context)
        else:
            # If token doesn't exist, return plain text
            return text

    def apply_style_token(self, token: StyleToken, text: str) -> str:
        """
        Apply a style using a StyleToken object.

        Args:
            token: StyleToken object to apply
            text: Text to style

        Returns:
            str: The styled text
        """
        return render_text(text, token, self.context)

    def apply_raw_codes(self, text: str, *codes: int) -> str:
        """
        Apply raw ANSI codes to text.

        Args:
            text: Text to style
            *codes: ANSI codes to apply

        Returns:
            str: The styled text
        """
        return render_text(text, list(codes), self.context)

    def set_theme(self, theme: ThemeConfig) -> None:
        """
        Set the current theme for the engine.

        Args:
            theme: The new theme to use
        """
        self.theme = theme
        self.context.currentTheme = theme

    def set_context(self, context: StylingContext) -> None:
        """
        Set the styling context.

        Args:
            context: The new context to use
        """
        self.context = context

    def get_context(self) -> StylingContext:
        """
        Get the current styling context.

        Returns:
            StylingContext: The current context
        """
        return self.context

    def is_styling_enabled(self) -> bool:
        """
        Check if styling is currently enabled.

        Returns:
            bool: True if styling is enabled, False otherwise
        """
        return self.context.enabled

    def render_plain(self, token_name: str, text: str) -> str:
        """
        Render text as plain text without any styling.

        Args:
            token_name: Name of the token (used to get fallback if available)
            text: Text to render as plain

        Returns:
            str: Plain text without styling
        """
        if token_name in self.theme.tokens:
            token = self.theme.tokens[token_name]
            return render_plain(text, token)
        else:
            return text


# Global styling engine instance for convenience
_default_engine: Optional[StylingEngine] = None


def get_styling_engine() -> StylingEngine:
    """
    Get the default styling engine instance.

    Returns:
        StylingEngine: The default styling engine
    """
    global _default_engine
    if _default_engine is None:
        _default_engine = StylingEngine()
    return _default_engine


def apply_style(token_name: str, text: str) -> str:
    """
    Apply a style to text using the default styling engine.

    Args:
        token_name: Name of the style token to apply
        text: Text to style

    Returns:
        str: The styled text
    """
    engine = get_styling_engine()
    return engine.apply_style(token_name, text)


def apply_style_token(token: StyleToken, text: str) -> str:
    """
    Apply a style using a StyleToken object with the default engine.

    Args:
        token: StyleToken object to apply
        text: Text to style

    Returns:
        str: The styled text
    """
    engine = get_styling_engine()
    return engine.apply_style_token(token, text)


def set_theme(theme: ThemeConfig) -> None:
    """
    Set the theme for the default styling engine.

    Args:
        theme: The new theme to use
    """
    engine = get_styling_engine()
    engine.set_theme(theme)


def is_styling_enabled() -> bool:
    """
    Check if styling is enabled in the default engine.

    Returns:
        bool: True if styling is enabled, False otherwise
    """
    engine = get_styling_engine()
    return engine.is_styling_enabled()


def reset_engine() -> None:
    """
    Reset the default engine to create a new instance.
    """
    global _default_engine
    _default_engine = None