"""
Type definitions for the styling system.

This module defines the core data structures used by the styling system,
including StyleToken, ThemeConfig, and StylingContext as specified
in the data model.
"""

from typing import Dict, Any, Optional, List
from dataclasses import dataclass
import os


@dataclass
class StyleToken:
    """
    Represents a named identifier for visual styling with associated ANSI formatting properties.

    Attributes:
        name: The token identifier (e.g., "heading", "success", "error")
        properties: ANSI formatting properties (color, bold, dim, etc.)
        fallback: Plain text representation when styling is disabled
        description: Human-readable description of the token's purpose
    """
    name: str
    properties: List[int]
    fallback: str = ""
    description: str = ""

    def __post_init__(self):
        """Validate the StyleToken after initialization."""
        if not self.name:
            raise ValueError("StyleToken name cannot be empty")
        if not isinstance(self.properties, list):
            raise ValueError("StyleToken properties must be a list of ANSI codes")
        if not self.fallback:
            # Set default fallback to empty string if not provided
            self.fallback = ""


@dataclass
class ThemeConfig:
    """
    Represents theme configuration that maps style tokens to specific ANSI formatting codes.

    Attributes:
        name: Theme identifier (e.g., "default", "dark", "high-contrast")
        tokens: Mapping of token names to StyleToken objects
        default: Whether this is the default theme
        metadata: Additional theme information (author, version, etc.)
    """
    name: str
    tokens: Dict[str, StyleToken]
    default: bool = False
    metadata: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        """Validate the ThemeConfig after initialization."""
        if not self.name:
            raise ValueError("ThemeConfig name cannot be empty")
        if not isinstance(self.tokens, dict):
            raise ValueError("ThemeConfig tokens must be a dictionary")
        if self.metadata is None:
            self.metadata = {}


@dataclass
class StylingContext:
    """
    Represents environment-specific styling settings and runtime configuration.

    Attributes:
        noColor: Whether NO_COLOR environment variable is set
        supportsAnsi: Whether the terminal supports ANSI codes
        currentTheme: The currently active theme configuration
        enabled: Whether styling is currently enabled
        terminalCapabilities: Information about terminal styling capabilities
    """
    noColor: bool = False
    supportsAnsi: bool = True
    currentTheme: Optional[ThemeConfig] = None
    enabled: bool = True
    terminalCapabilities: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        """Initialize the StylingContext after creation."""
        if self.terminalCapabilities is None:
            self.terminalCapabilities = {}

        # Check if NO_COLOR environment variable is set
        if os.environ.get('NO_COLOR'):
            self.noColor = True
            self.enabled = False

        # Determine if styling should be enabled based on environment
        if self.noColor or not self.supportsAnsi:
            self.enabled = False


# Type aliases for convenience
TokenName = str
TokenMap = Dict[TokenName, StyleToken]