"""
Unit tests for the styling system.

These tests verify that the styling system works correctly in both
styled and plain text modes.
"""

import os
import unittest
from src.styling.api import heading, success, warning, error, info, metadata, muted, highlight
from src.styling.core import StylingEngine, is_styling_enabled, reset_engine
from src.styling.context import get_current_context, StylingContext
from src.styling.ansi import format_code, RESET, DEFAULT_STYLES
from src.styling import tokens


class TestStylingAPI(unittest.TestCase):
    """Test the styling API functions."""

    def setUp(self):
        """Reset the styling engine before each test."""
        reset_engine()

    def test_heading_styling(self):
        """Test that heading function applies correct styling."""
        text = "Test Heading"
        result = heading(text)

        # When styling is enabled, result should contain ANSI codes
        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['heading'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            # When styling is disabled, should return plain text
            self.assertEqual(result, text)

    def test_success_styling(self):
        """Test that success function applies correct styling."""
        text = "Success message"
        result = success(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['success'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_warning_styling(self):
        """Test that warning function applies correct styling."""
        text = "Warning message"
        result = warning(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['warning'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_error_styling(self):
        """Test that error function applies correct styling."""
        text = "Error message"
        result = error(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['error'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_info_styling(self):
        """Test that info function applies correct styling."""
        text = "Info message"
        result = info(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['info'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_metadata_styling(self):
        """Test that metadata function applies correct styling."""
        text = "Metadata info"
        result = metadata(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['muted'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_muted_styling(self):
        """Test that muted function applies correct styling."""
        text = "Muted text"
        result = muted(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['muted'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_highlight_styling(self):
        """Test that highlight function applies correct styling."""
        text = "Highlighted text"
        result = highlight(text)

        if is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['highlight'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)


class TestStylingWithNoColor(unittest.TestCase):
    """Test the styling system with NO_COLOR environment variable."""

    def setUp(self):
        """Set up test with NO_COLOR enabled."""
        # Save original environment
        self.original_no_color = os.environ.get('NO_COLOR')
        # Set NO_COLOR
        os.environ['NO_COLOR'] = '1'
        # Reset the engine to pick up the new environment
        reset_engine()

    def tearDown(self):
        """Restore original environment."""
        if self.original_no_color is not None:
            os.environ['NO_COLOR'] = self.original_no_color
        else:
            os.environ.pop('NO_COLOR', None)
        reset_engine()

    def test_all_functions_return_plain_text_with_no_color(self):
        """Test that all styling functions return plain text when NO_COLOR is set."""
        test_text = "Test message"

        self.assertEqual(heading(test_text), test_text)
        self.assertEqual(success(test_text), test_text)
        self.assertEqual(warning(test_text), test_text)
        self.assertEqual(error(test_text), test_text)
        self.assertEqual(info(test_text), test_text)
        self.assertEqual(metadata(test_text), test_text)
        self.assertEqual(muted(test_text), test_text)
        self.assertEqual(highlight(test_text), test_text)

    def test_styling_engine_disabled_with_no_color(self):
        """Test that the styling engine is disabled when NO_COLOR is set."""
        engine = StylingEngine()
        self.assertFalse(engine.is_styling_enabled())


class TestStylingEngine(unittest.TestCase):
    """Test the styling engine functionality."""

    def setUp(self):
        """Reset the styling engine before each test."""
        reset_engine()

    def test_styling_engine_apply_style(self):
        """Test that the styling engine can apply styles."""
        engine = StylingEngine()
        text = "Styled text"
        result = engine.apply_style('success', text)

        if engine.is_styling_enabled():
            expected_start = format_code(*DEFAULT_STYLES['success'])
            self.assertTrue(result.startswith(expected_start))
            self.assertTrue(result.endswith(RESET))
            self.assertIn(text, result)
        else:
            self.assertEqual(result, text)

    def test_styling_engine_with_custom_context(self):
        """Test that the styling engine works with custom context."""
        # Create a context with styling disabled
        disabled_context = StylingContext(
            noColor=True,
            supportsAnsi=False,
            enabled=False
        )

        engine = StylingEngine(context=disabled_context)
        text = "Plain text"
        result = engine.apply_style('success', text)

        # Should return plain text since styling is disabled
        self.assertEqual(result, text)
        self.assertFalse(engine.is_styling_enabled())

    def test_render_plain_method(self):
        """Test the render_plain method."""
        engine = StylingEngine()
        text = "Plain text"
        result = engine.render_plain('success', text)

        # Should return plain text regardless of context
        self.assertEqual(result, text)


class TestTokens(unittest.TestCase):
    """Test the token system."""

    def test_token_creation(self):
        """Test that tokens are created with correct properties."""
        heading_token = tokens.get_token('heading')
        self.assertEqual(heading_token.name, 'heading')
        self.assertEqual(heading_token.properties, DEFAULT_STYLES['heading'])
        self.assertEqual(heading_token.description, "Bold cyan text for section titles and major headers")

    def test_unknown_token(self):
        """Test that unknown tokens return a default token."""
        unknown_token = tokens.get_token('unknown_token')
        self.assertEqual(unknown_token.name, 'unknown_token')
        self.assertEqual(unknown_token.properties, [])
        self.assertIn('unknown', unknown_token.description.lower())


if __name__ == '__main__':
    # Run the tests
    unittest.main()