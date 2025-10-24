#!/bin/bash
# Build script for creating a standalone macOS application

echo "Building Markdown Viewer macOS app..."

# Clean previous build
echo "Cleaning previous build..."
rm -rf build dist

# Build the app
echo "Building application..."
python setup.py py2app

# Check if build was successful
if [ -d "dist/Markdown Viewer.app" ]; then
    echo ""
    echo "✓ Build successful!"
    echo ""
    echo "The application has been created at: dist/Markdown Viewer.app"
    echo ""
    echo "You can now:"
    echo "  1. Open the app: open \"dist/Markdown Viewer.app\""
    echo "  2. Move it to Applications: mv \"dist/Markdown Viewer.app\" /Applications/"
    echo ""
else
    echo ""
    echo "✗ Build failed. Check the error messages above."
    echo ""
    exit 1
fi
