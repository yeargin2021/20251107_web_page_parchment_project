#!/usr/bin/env python3
"""
Page Generator for Declaration of Independence Themed Website

This script allows you to easily create new pages using the same theme
by replacing placeholders in the HTML template.
"""

import os
import sys
from pathlib import Path

def create_page(title, content, filename=None):
    """
    Create a new HTML page using the template.
    
    Args:
        title (str): The page title
        content (str): The main content (can include HTML tags)
        filename (str, optional): Output filename. If not provided, 
                                 it will be generated from the title
    """
    
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    template_path = script_dir / "template.html"
    
    if not template_path.exists():
        print("Error: template.html not found!")
        return False
    
    # Read the template
    with open(template_path, 'r', encoding='utf-8') as f:
        template_content = f.read()
    
    # Replace placeholders
    page_content = template_content.replace('{{PAGE_TITLE}}', title)
    page_content = page_content.replace('{{PAGE_CONTENT}}', content)
    
    # Generate filename if not provided
    if filename is None:
        # Create a safe filename from the title
        safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_title = safe_title.replace(' ', '_').lower()
        filename = f"{safe_title}.html"
    
    # Ensure filename ends with .html
    if not filename.endswith('.html'):
        filename += '.html'
    
    output_path = script_dir / filename
    
    # Write the new page
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(page_content)
    
    print(f"✓ Created page: {filename}")
    return True

def main():
    """Main function to handle command line arguments or interactive mode."""
    
    if len(sys.argv) == 1:
        # Interactive mode
        print("=== Page Generator ===")
        print("Create new pages with Declaration of Independence theme\n")
        
        title = input("Enter page title: ").strip()
        if not title:
            print("Error: Title cannot be empty!")
            return
        
        print("\nEnter page content (you can use HTML tags):")
        print("For simple text, just type it. For multiple paragraphs, use <p> tags.")
        print("Type 'END' on a new line when finished:")
        
        content_lines = []
        while True:
            line = input()
            if line.strip().upper() == 'END':
                break
            content_lines.append(line)
        
        content = '\n'.join(content_lines).strip()
        if not content:
            print("Error: Content cannot be empty!")
            return
        
        # If content doesn't contain HTML tags, format it nicely
        if not any(tag in content.lower() for tag in ['<p>', '<h1>', '<h2>', '<h3>', '<div>']):
            if '\n' in content:
                # Multiple lines - wrap each in <p> tags
                paragraphs = [line.strip() for line in content.split('\n') if line.strip()]
                content = '\n'.join(f'<p>{p}</p>' for p in paragraphs)
            else:
                # Single line - use centered class for emphasis
                content = f'<p class="centered">{content}</p>'
        
        # Add decorative ornaments
        content = f'<div class="ornament">❦</div>\n{content}\n<div class="ornament">❦</div>'
        
        filename = input("\nEnter filename (or press Enter for auto-generated): ").strip()
        if not filename:
            filename = None
        
        create_page(title, content, filename)
        
    elif len(sys.argv) == 3:
        # Command line mode: script.py "title" "content"
        title = sys.argv[1]
        content = sys.argv[2]
        
        # Format simple content
        if not any(tag in content.lower() for tag in ['<p>', '<h1>', '<h2>', '<h3>', '<div>']):
            content = f'<p class="centered">{content}</p>'
        
        # Add decorative ornaments
        content = f'<div class="ornament">❦</div>\n{content}\n<div class="ornament">❦</div>'
        
        create_page(title, content)
        
    else:
        print("Usage:")
        print("  Interactive mode: python3 generate_page.py")
        print("  Command line:     python3 generate_page.py \"Page Title\" \"Content\"")

if __name__ == "__main__":
    main()