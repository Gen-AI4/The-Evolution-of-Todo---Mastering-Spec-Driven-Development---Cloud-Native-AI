# Quickstart Guide: CLI Styling System

**Feature**: 1-cli-styling-system
**Created**: 2025-12-28
**Version**: 1.0.0

---

## Getting Started

### Installation
The styling system is integrated into the main CLI application. No additional installation is required.

### Basic Usage

#### Using Predefined Style Tokens
```python
from styling.api import heading, success, warning, error, metadata

# Apply different styles to text
print(heading("My Todo List"))
print(success("Task completed successfully"))
print(warning("Task is due soon"))
print(error("Failed to delete task"))
print(metadata("Created: 2025-12-28"))
```

#### Using the Styling Engine Directly
```python
from styling.core import StylingEngine

engine = StylingEngine()
styled_text = engine.apply_style("success", "Operation completed")
print(styled_text)
```

### Environment Configuration

#### NO_COLOR Support
The styling system automatically detects the `NO_COLOR` environment variable:
```bash
# Disable all styling
NO_COLOR=1 python todo_app.py

# Or set to any non-empty value
export NO_COLOR=1
python todo_app.py
```

#### Custom Themes
Create a theme configuration file (e.g., `my_theme.json`) and load it:
```python
from styling.theme import ThemeManager

theme_manager = ThemeManager()
custom_theme = theme_manager.load_theme_from_file("my_theme.json")
engine.set_theme(custom_theme)
```

### Available Style Tokens

| Token | Visual Style | Use Case |
|-------|--------------|----------|
| heading | Bold + Cyan | Section titles and major headers |
| success | Green | Successful operations |
| warning | Yellow | Non-critical issues |
| error | Red | Errors and failures |
| metadata | Dim Gray | Supplementary information |
| command | Custom | Command names |
| log | Custom | Log messages |
| prompt | Custom | Interactive prompts |
| interactive | Custom | Interactive elements |
| separator | Custom | Section dividers |

---

## Integration with Existing Code

### Replacing Plain Text Output
Before:
```python
print("Task added successfully")
```

After:
```python
from styling.api import success
print(success("Task added successfully"))
```

### Using in Command Handlers
```python
def add_task_handler(task_text):
    try:
        # Add task logic here
        task = add_task(task_text)
        print(success(f"Task '{task.title}' added successfully"))
    except Exception as e:
        print(error(f"Failed to add task: {str(e)}"))
```

---

## Testing

### Unit Tests
```python
import unittest
from styling.api import success

class TestStyling(unittest.TestCase):
    def test_success_styling(self):
        result = success("test message")
        # With styling enabled, result should contain ANSI codes
        # With NO_COLOR or styling disabled, result should be plain text
        self.assertIsInstance(result, str)
        self.assertEqual(result, "test message")  # When NO_COLOR is set
```

### Testing with NO_COLOR
```bash
# Run tests with styling disabled
NO_COLOR=1 python -m pytest tests/test_styling.py
```

---

## Troubleshooting

### Styling Not Working
1. Check if your terminal supports ANSI codes
2. Verify that styling hasn't been disabled via NO_COLOR
3. Ensure the styling module is properly imported

### Output Looks Garbled
1. Some terminals may not properly render ANSI codes
2. Set NO_COLOR=1 to disable styling completely
3. Check terminal compatibility with ANSI escape sequences

### Custom Themes Not Loading
1. Verify the theme file format is valid JSON
2. Ensure all required tokens are defined in the theme
3. Check file permissions and path