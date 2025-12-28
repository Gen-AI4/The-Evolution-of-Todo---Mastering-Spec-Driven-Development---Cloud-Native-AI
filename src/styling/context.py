"""
Environment detection and context management for the styling system.

This module handles detection of terminal capabilities, environment variables
like NO_COLOR, and manages the styling context that determines how styling
should be applied.
"""

import os
import sys
from typing import Dict, Any, Optional
from .types import StylingContext, ThemeConfig


def detect_styling_context(custom_theme: Optional[ThemeConfig] = None) -> StylingContext:
    """
    Detect and create a styling context based on the current environment.

    Args:
        custom_theme: Optional custom theme to use instead of default

    Returns:
        StylingContext: The detected styling context
    """
    # Check if NO_COLOR environment variable is set
    no_color_set = 'NO_COLOR' in os.environ and os.environ['NO_COLOR'] != ''

    # Check if output is being redirected (to a file, pipe, etc.)
    output_redirected = not sys.stdout.isatty()

    # Check if we're in a CI environment (often doesn't support colors)
    is_ci = any(key in os.environ for key in ['CI', 'CONTINUOUS_INTEGRATION', 'BUILD_NUMBER'])

    # Determine if ANSI codes are supported
    supports_ansi = (
        sys.stdout.isatty() and  # Terminal supports ANSI
        not output_redirected and  # Not redirected to file/pipe
        not is_ci and  # Not in CI environment
        os.name != 'nt'  # Not Windows (simplified check)
    )

    # On Windows, check for Windows 10+ which supports ANSI
    if os.name == 'nt':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)  # Enable ANSI on Windows
        supports_ansi = True

    # Determine if styling should be enabled
    styling_enabled = not no_color_set and supports_ansi

    # Create terminal capabilities info
    terminal_capabilities: Dict[str, Any] = {
        'supports_ansi': supports_ansi,
        'supports_colors': supports_ansi,
        'is_tty': sys.stdout.isatty(),
        'is_ci': is_ci,
        'is_redirected': output_redirected,
        'platform': os.name,
    }

    return StylingContext(
        noColor=no_color_set,
        supportsAnsi=supports_ansi,
        currentTheme=custom_theme,
        enabled=styling_enabled,
        terminalCapabilities=terminal_capabilities
    )


def get_no_color_mode() -> bool:
    """
    Check if NO_COLOR environment variable is set.

    Returns:
        bool: True if NO_COLOR is set, False otherwise
    """
    return 'NO_COLOR' in os.environ and os.environ['NO_COLOR'] != ''


def supports_color() -> bool:
    """
    Determine if the current environment supports colored output.

    Returns:
        bool: True if color is supported, False otherwise
    """
    if get_no_color_mode():
        return False

    # Check if we're in a terminal that supports ANSI
    return sys.stdout.isatty()


def is_ci_environment() -> bool:
    """
    Check if running in a CI environment.

    Returns:
        bool: True if in CI environment, False otherwise
    """
    ci_vars = ['CI', 'CONTINUOUS_INTEGRATION', 'BUILD_NUMBER', 'GITHUB_ACTIONS']
    return any(var in os.environ for var in ci_vars)


# Global context instance (can be overridden if needed)
_current_context: Optional[StylingContext] = None


def get_current_context() -> StylingContext:
    """
    Get the current styling context.

    Returns:
        StylingContext: The current styling context
    """
    global _current_context
    if _current_context is None:
        _current_context = detect_styling_context()
    return _current_context


def set_current_context(context: StylingContext) -> None:
    """
    Set the current styling context.

    Args:
        context: The new styling context to use
    """
    global _current_context
    _current_context = context