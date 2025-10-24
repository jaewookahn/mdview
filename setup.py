"""
Setup script for creating a standalone macOS application
"""

from setuptools import setup

APP = ['mdview.py']
DATA_FILES = ['sample.md', 'README.md']
OPTIONS = {
    'argv_emulation': True,
    'packages': ['PyQt5', 'markdown'],
    'includes': ['PyQt5.QtCore', 'PyQt5.QtGui', 'PyQt5.QtWidgets', 'html.parser'],
    'excludes': ['setuptools', 'pkg_resources', 'numpy', 'scipy', 'matplotlib', 'pytest'],
    'frameworks': ['/usr/local/Caskroom/miniconda/base/lib/libffi.8.dylib'],
    'plist': {
        'CFBundleName': 'Markdown Viewer',
        'CFBundleDisplayName': 'Markdown Viewer',
        'CFBundleIdentifier': 'com.mdviewer.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'NSHumanReadableCopyright': 'Open Source',
        'CFBundleDocumentTypes': [
            {
                'CFBundleTypeName': 'Markdown Document',
                'CFBundleTypeRole': 'Viewer',
                'CFBundleTypeExtensions': ['md', 'markdown', 'mdown'],
                'LSHandlerRank': 'Alternate',
            }
        ],
    }
}

setup(
    name='MarkdownViewer',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
