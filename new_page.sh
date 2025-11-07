#!/bin/bash

# Simple page generator script
# Usage: ./new_page.sh "Page Title" "Content"

if [ $# -eq 0 ]; then
    echo "Starting interactive page generator..."
    python3 generate_page.py
elif [ $# -eq 2 ]; then
    echo "Creating page with title: $1"
    python3 generate_page.py "$1" "$2"
else
    echo "Usage:"
    echo "  Interactive mode: ./new_page.sh"
    echo "  Quick mode:       ./new_page.sh \"Page Title\" \"Content\""
fi