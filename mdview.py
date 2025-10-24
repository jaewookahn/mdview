#!/usr/bin/env python3
"""
Markdown Viewer - A simple PyQt-based markdown viewer application
"""

import sys
import markdown
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTextBrowser, QFileDialog,
    QAction, QMessageBox, QVBoxLayout, QWidget, QToolBar
)
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QIcon, QFont


class MarkdownViewer(QMainWindow):
    """Main window for the Markdown Viewer application"""

    def __init__(self):
        super().__init__()
        self.current_file = None
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Markdown Viewer")
        self.setGeometry(100, 100, 1000, 700)

        # Create central widget and layout
        central_widget = QWidget()
        layout = QVBoxLayout()

        # Create text browser for markdown display
        self.browser = QTextBrowser()
        self.browser.setOpenExternalLinks(True)
        self.browser.setFont(QFont("Arial", 11))

        # Set custom CSS for better markdown rendering
        self.browser.document().setDefaultStyleSheet(self.get_markdown_css())

        layout.addWidget(self.browser)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Create menu bar
        self.create_menu_bar()

        # Create toolbar
        self.create_toolbar()

        # Show welcome message
        self.show_welcome()

    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&File")

        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.setStatusTip("Open a markdown file")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        reload_action = QAction("&Reload", self)
        reload_action.setShortcut("Ctrl+R")
        reload_action.setStatusTip("Reload current file")
        reload_action.triggered.connect(self.reload_file)
        file_menu.addAction(reload_action)

        file_menu.addSeparator()

        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.setStatusTip("Exit application")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Help menu
        help_menu = menubar.addMenu("&Help")

        about_action = QAction("&About", self)
        about_action.setStatusTip("About Markdown Viewer")
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        # Status bar
        self.statusBar().showMessage("Ready")

    def create_toolbar(self):
        """Create the toolbar"""
        toolbar = QToolBar()
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)
        toolbar.addAction(open_action)

        reload_action = QAction("Reload", self)
        reload_action.triggered.connect(self.reload_file)
        toolbar.addAction(reload_action)

    def get_markdown_css(self):
        """Return CSS for styling markdown content"""
        return """
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 900px;
                margin: 20px;
            }
            h1, h2, h3, h4, h5, h6 {
                margin-top: 24px;
                margin-bottom: 16px;
                font-weight: 600;
                line-height: 1.25;
            }
            h1 { font-size: 2em; border-bottom: 1px solid #eaecef; padding-bottom: 0.3em; }
            h2 { font-size: 1.5em; border-bottom: 1px solid #eaecef; padding-bottom: 0.3em; }
            h3 { font-size: 1.25em; }
            h4 { font-size: 1em; }
            h5 { font-size: 0.875em; }
            h6 { font-size: 0.85em; color: #6a737d; }

            p { margin-bottom: 16px; }

            a { color: #0366d6; text-decoration: none; }
            a:hover { text-decoration: underline; }

            code {
                padding: 0.2em 0.4em;
                margin: 0;
                font-size: 85%;
                background-color: #f6f8fa;
                border-radius: 3px;
                font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            }

            pre {
                padding: 16px;
                overflow: auto;
                font-size: 85%;
                line-height: 1.45;
                background-color: #f6f8fa;
                border-radius: 3px;
                margin-bottom: 16px;
            }

            pre code {
                display: inline;
                padding: 0;
                margin: 0;
                overflow: visible;
                line-height: inherit;
                background-color: transparent;
                border: 0;
            }

            blockquote {
                padding: 0 1em;
                color: #6a737d;
                border-left: 0.25em solid #dfe2e5;
                margin: 0 0 16px 0;
            }

            ul, ol { padding-left: 2em; margin-bottom: 16px; }
            li { margin-bottom: 4px; }

            table {
                border-collapse: collapse;
                margin-bottom: 16px;
                width: 100%;
            }

            table th, table td {
                padding: 6px 13px;
                border: 1px solid #dfe2e5;
            }

            table th {
                font-weight: 600;
                background-color: #f6f8fa;
            }

            table tr:nth-child(2n) {
                background-color: #f6f8fa;
            }

            hr {
                height: 0.25em;
                padding: 0;
                margin: 24px 0;
                background-color: #e1e4e8;
                border: 0;
            }

            img {
                max-width: 100%;
                box-sizing: border-box;
            }
        """

    def show_welcome(self):
        """Show welcome message"""
        welcome_html = """
        <div style="text-align: center; margin-top: 100px;">
            <h1>Welcome to Markdown Viewer</h1>
            <p style="font-size: 16px; color: #666;">
                Open a markdown file to get started<br>
                <kbd>Ctrl+O</kbd> or use File → Open
            </p>
        </div>
        """
        self.browser.setHtml(welcome_html)

    def open_file(self):
        """Open a markdown file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Markdown File",
            "",
            "Markdown Files (*.md *.markdown *.mdown);;All Files (*.*)"
        )

        if file_path:
            self.load_file(file_path)

    def load_file(self, file_path):
        """Load and display a markdown file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                markdown_text = f.read()

            # Convert markdown to HTML
            html = markdown.markdown(
                markdown_text,
                extensions=[
                    'extra',
                    'codehilite',
                    'tables',
                    'fenced_code',
                    'nl2br',
                    'sane_lists',
                    'toc'
                ]
            )

            # Set the HTML in the browser
            self.browser.setHtml(html)

            # Update current file and window title
            self.current_file = file_path
            self.setWindowTitle(f"Markdown Viewer - {Path(file_path).name}")
            self.statusBar().showMessage(f"Loaded: {file_path}")

        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to open file:\n{str(e)}"
            )
            self.statusBar().showMessage("Error loading file")

    def reload_file(self):
        """Reload the current file"""
        if self.current_file:
            self.load_file(self.current_file)
            self.statusBar().showMessage("File reloaded")
        else:
            QMessageBox.information(
                self,
                "No File",
                "No file is currently open."
            )

    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self,
            "About Markdown Viewer",
            "<h2>Markdown Viewer</h2>"
            "<p>A simple PyQt-based markdown viewer application</p>"
            "<p>Features:</p>"
            "<ul>"
            "<li>Render markdown files with syntax highlighting</li>"
            "<li>Support for tables, code blocks, and more</li>"
            "<li>Clean, GitHub-style rendering</li>"
            "</ul>"
        )


def main():
    """Main entry point for the application"""
    app = QApplication(sys.argv)
    app.setApplicationName("Markdown Viewer")

    viewer = MarkdownViewer()
    viewer.show()

    # If a file path is provided as command line argument, open it
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        if Path(file_path).exists():
            viewer.load_file(file_path)

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
