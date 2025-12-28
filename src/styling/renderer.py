"""
ANSI renderer for the styling system.

This module handles the actual rendering of styled text by applying
ANSI escape codes based on the styling context and token definitions.
"""

from typing import Union, List
from .types import StylingContext, StyleToken
from .ansi import format_code, RESET
from .context import get_current_context


class ANSI_Renderer:
    """
    Renders styled text using ANSI escape codes based on the current context.
    """

    def __init__(self, context: StylingContext = None):
        """
        Initialize the renderer with an optional context.

        Args:
            context: Styling context to use (defaults to current context)
        """
        self.context = context or get_current_context()

    def render(self, text: str, token: Union[StyleToken, List[int]], context: StylingContext = None) -> str:
        """
        Render text with the specified style token or ANSI codes.

        Args:
            text: The text to render
            token: Either a StyleToken object or a list of ANSI codes
            context: Optional context to override the default

        Returns:
            str: The rendered text with appropriate ANSI codes or plain text
        """
        current_context = context or self.context

        # If styling is disabled (NO_COLOR, CI environment, etc.), return plain text
        if not current_context.enabled:
            # If we have a StyleToken, use its fallback; otherwise return plain text
            if isinstance(token, StyleToken):
                return token.fallback if token.fallback else text
            return text

        # Get ANSI codes from the token
        ansi_codes = []
        if isinstance(token, StyleToken):
            ansi_codes = token.properties
        elif isinstance(token, list):
            ansi_codes = token
        else:
            # If we get an unexpected type, return plain text
            return text

        # Apply the ANSI formatting
        if ansi_codes:
            formatted_start = format_code(*ansi_codes)
            return f"{formatted_start}{text}{RESET}"
        else:
            # If no codes, return plain text
            return text

    def render_with_context(self, text: str, token: Union[StyleToken, List[int]],
                          no_color: bool = False, supports_ansi: bool = True) -> str:
        """
        Render text with a custom context specified by parameters.

        Args:
            text: The text to render
            token: Either a StyleToken object or a list of ANSI codes
            no_color: Whether to disable color (simulate NO_COLOR)
            supports_ansi: Whether ANSI codes are supported

        Returns:
            str: The rendered text based on the specified context
        """
        temp_context = StylingContext(
            noColor=no_color,
            supportsAnsi=supports_ansi,
            currentTheme=self.context.currentTheme,
            enabled=not no_color and supports_ansi,
            terminalCapabilities=self.context.terminalCapabilities
        )

        return self.render(text, token, temp_context)


# Global renderer instance for convenience
_default_renderer = ANSI_Renderer()


def render_text(text: str, token: Union[StyleToken, List[int]], context: StylingContext = None) -> str:
    """
    Convenience function to render styled text.

    Args:
        text: The text to render
        token: Either a StyleToken object or a list of ANSI codes
        context: Optional context to override the default

    Returns:
        str: The rendered text with appropriate ANSI codes or plain text
    """
    return _default_renderer.render(text, token, context)


def render_plain(text: str, token: Union[StyleToken, List[int]]) -> str:
    """
    Render text as plain text (no styling) regardless of context.

    Args:
        text: The text to render
        token: Either a StyleToken object or a list of ANSI codes

    Returns:
        str: Plain text without any ANSI codes
    """
    # Create a context with styling disabled
    plain_context = StylingContext(
        noColor=True,
        supportsAnsi=False,
        enabled=False
    )
    return _default_renderer.render(text, token, plain_context)


def render_with_codes(text: str, *codes: int) -> str:
    """
    Render text with specific ANSI codes.

    Args:
        text: The text to render
        *codes: Variable number of ANSI codes to apply

    Returns:
        str: The text with specified ANSI codes applied
    """
    if not codes or get_current_context().noColor:
        return text

    formatted_start = format_code(*codes)
    return f"{formatted_start}{text}{RESET}"