# Markdown Viewer

A simple, elegant markdown viewer built with PyQt5.

## Features

- Clean, GitHub-style markdown rendering
- Support for tables, code blocks, and syntax highlighting
- File opening and reloading
- Keyboard shortcuts for common actions
- Command-line file opening support

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install PyQt5 markdown
```

## Usage

### Run the application

```bash
python mdview.py
```

### Open a file from command line

```bash
python mdview.py path/to/file.md
```

### Keyboard Shortcuts

- `Ctrl+O` - Open a markdown file
- `Ctrl+R` - Reload the current file
- `Ctrl+Q` - Quit the application

## Building a Standalone macOS App

To create a standalone macOS application that doesn't require Python to be installed:

1. Install the build dependencies:

```bash
pip install -r requirements.txt
```

2. Run the build script:

```bash
chmod +x build_app.sh
./build_app.sh
```

Or build manually:

```bash
python setup.py py2app
```

3. The standalone app will be created at `dist/mdview.app`

4. Move it to your Applications folder:

```bash
mv dist/mdview.app /Applications/
```

Now you can launch "Markdown Viewer" from your Applications folder or Spotlight!

### Opening Files with the App

Once installed in Applications, you can:
- Double-click the app to launch it
- Right-click any .md file → Open With → Markdown Viewer
- Drag and drop .md files onto the app icon

## Supported Markdown Features

- Headings (H1-H6)
- Bold and italic text
- Links and images
- Code blocks with syntax highlighting
- Inline code
- Tables
- Blockquotes
- Ordered and unordered lists
- Horizontal rules

## Requirements

- Python 3.6+
- PyQt5
- markdown

## License

This project is open source and available for use.
