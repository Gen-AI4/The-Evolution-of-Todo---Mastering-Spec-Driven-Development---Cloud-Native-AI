"""
Token definitions for the styling system.

This module defines all the available style tokens with their
ANSI formatting properties as specified in the requirements.
"""

from .types import StyleToken, ThemeConfig
from .ansi import DEFAULT_STYLES


# Define all supported style tokens
HEADING_TOKEN = StyleToken(
    name="heading",
    properties=DEFAULT_STYLES['heading'],
    fallback="",
    description="Bold cyan text for section titles and major headers"
)

SUCCESS_TOKEN = StyleToken(
    name="success",
    properties=DEFAULT_STYLES['success'],
    fallback="",
    description="Green text for successful operations or positive outcomes"
)

ERROR_TOKEN = StyleToken(
    name="error",
    properties=DEFAULT_STYLES['error'],
    fallback="",
    description="Bold red text for errors, failures, or critical problems"
)

WARNING_TOKEN = StyleToken(
    name="warning",
    properties=DEFAULT_STYLES['warning'],
    fallback="",
    description="Yellow text to alert users to potential issues"
)

INFO_TOKEN = StyleToken(
    name="info",
    properties=DEFAULT_STYLES['info'],
    fallback="",
    description="Blue text for informational messages"
)

MUTED_TOKEN = StyleToken(
    name="muted",
    properties=DEFAULT_STYLES['muted'],
    fallback="",
    description="Dim gray text for supplementary information"
)

HIGHLIGHT_TOKEN = StyleToken(
    name="highlight",
    properties=DEFAULT_STYLES['highlight'],
    fallback="",
    description="Underlined text to highlight important elements"
)

COMMAND_TOKEN = StyleToken(
    name="command",
    properties=DEFAULT_STYLES.get('command', [36]),  # cyan
    fallback="",
    description="Styling for command names or executable elements"
)

LOG_TOKEN = StyleToken(
    name="log",
    properties=DEFAULT_STYLES.get('log', [90]),  # bright black/dim gray
    fallback="",
    description="Styling for system or application log messages"
)

PROMPT_TOKEN = StyleToken(
    name="prompt",
    properties=DEFAULT_STYLES.get('prompt', [34]),  # blue
    fallback="",
    description="Styling for interactive prompts that require user input"
)

INTERACTIVE_TOKEN = StyleToken(
    name="interactive",
    properties=DEFAULT_STYLES.get('interactive', [1, 35]),  # bold magenta
    fallback="",
    description="Styling for interactive elements in prompts"
)

SEPARATOR_TOKEN = StyleToken(
    name="separator",
    properties=DEFAULT_STYLES.get('separator', [90]),  # bright black/dim gray
    fallback="",
    description="Styling for section dividers and horizontal rules"
)


# Create a dictionary of all tokens
TOKENS = {
    'heading': HEADING_TOKEN,
    'success': SUCCESS_TOKEN,
    'error': ERROR_TOKEN,
    'warning': WARNING_TOKEN,
    'info': INFO_TOKEN,
    'muted': MUTED_TOKEN,
    'highlight': HIGHLIGHT_TOKEN,
    'command': COMMAND_TOKEN,
    'log': LOG_TOKEN,
    'prompt': PROMPT_TOKEN,
    'interactive': INTERACTIVE_TOKEN,
    'separator': SEPARATOR_TOKEN,
}


# Create the default theme configuration
DEFAULT_THEME = ThemeConfig(
    name="default",
    tokens=TOKENS,
    default=True,
    metadata={
        "author": "CLI Styling System",
        "version": "1.0.0",
        "description": "Default theme with standard styling for CLI applications"
    }
)


def get_token(token_name: str) -> StyleToken:
    """
    Get a token by name.

    Args:
        token_name: Name of the token to retrieve

    Returns:
        StyleToken: The requested token, or a default token if not found
    """
    return TOKENS.get(token_name, StyleToken(
        name=token_name,
        properties=[],
        fallback="",
        description=f"Unknown token: {token_name}"
    ))


def register_token(token: StyleToken) -> None:
    """
    Register a new token in the system.

    Args:
        token: The StyleToken to register
    """
    TOKENS[token.name] = token
    DEFAULT_THEME.tokens[token.name] = token