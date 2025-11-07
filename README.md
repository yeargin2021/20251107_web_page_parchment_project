# Declaration of Independence Themed Website Template

This project provides a beautiful, historically-inspired website template that mimics the aesthetic of the Declaration of Independence with parchment-like backgrounds and period-appropriate typography.

## 🎨 Features

- **Authentic Historical Styling**: Uses fonts and colors inspired by 18th-century documents
- **Parchment Background**: Gradient and textured background that resembles aged paper
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Easy Page Generation**: Simple tools to create new pages with the same theme
- **Print-Friendly**: Maintains the historical look when printed

## 📁 Project Structure

```
/Users/tommy/Projects/20251107_web_page_project/
├── index.html          # Main page with "The fox jumped over the lazy dog."
├── template.html       # Template file for generating new pages
├── styles.css          # All styling (fonts, colors, layout)
├── generate_page.py    # Python script for creating new pages
├── new_page.sh        # Shell script wrapper for easy page creation
└── README.md          # This documentation
```

## 🚀 Quick Start

### Viewing the Main Page

Simply open `index.html` in your web browser to see the styled page with your text.

### Creating New Pages

You have several options for creating new pages:

#### Option 1: Interactive Python Script

```bash
python3 generate_page.py
```

This will prompt you for:
- Page title
- Content (can be plain text or HTML)
- Optional filename

#### Option 2: Command Line (Python)

```bash
python3 generate_page.py "My New Page" "This is my content."
```

#### Option 3: Shell Script (Interactive)

```bash
./new_page.sh
```

#### Option 4: Shell Script (Quick)

```bash
./new_page.sh "My New Page" "This is my content."
```

## 🎨 Styling Details

### Fonts
- **Headings**: Cinzel (elegant serif, similar to Declaration of Independence)
- **Body Text**: Cormorant Garamond (classic serif, highly readable)
- **Fallbacks**: Times New Roman, serif

### Colors
- **Background**: Parchment gradient (#f4f1e8 to #ddd2bf)
- **Text**: Dark brown (#2c1810)
- **Headings**: Darker brown (#1a0f08)
- **Borders**: Muted brown with transparency

### Special Elements
- **Ornaments**: Decorative symbols (❦) for visual appeal
- **Centered Text**: Special styling for emphasized content
- **Borders**: Subtle decorative borders around content area
- **Shadows**: Soft shadows for depth and authenticity

## 📝 Content Formatting

### Simple Text
For simple text, just enter it normally. The generator will automatically format it appropriately.

### HTML Content
You can use HTML tags for more complex formatting:

```html
<h1>Main Heading</h1>
<h2>Subheading</h2>
<p>Regular paragraph text.</p>
<p class="centered">Centered, emphasized text.</p>
```

### Available CSS Classes
- `.centered` - Centers text and makes it italic with emphasis
- `.ornament` - For decorative symbols

## 🛠️ Customization

### Changing Colors
Edit `styles.css` and modify the CSS variables or color values:
- Background gradient colors
- Text colors (#2c1810, #1a0f08)
- Border colors (rgba(139, 125, 96, 0.3))

### Changing Fonts
Modify the `@import` statement in `styles.css` and update font-family declarations.

### Adding New Styles
Add new CSS classes to `styles.css` for custom formatting.

## 📱 Responsive Design

The template automatically adapts to different screen sizes:
- **Desktop**: Full layout with decorative borders
- **Tablet**: Adjusted padding and font sizes
- **Mobile**: Optimized for small screens

## 🖨️ Print Support

The template includes print-optimized styles that maintain the historical appearance when printed.

## 🔧 Technical Requirements

- Modern web browser (Chrome, Firefox, Safari, Edge)
- Python 3 (for page generation scripts)
- Text editor (for manual customization)

## 📄 Example Usage

1. **Create a quote page:**
   ```bash
   ./new_page.sh "Famous Quote" "In Congress, July 4, 1776. The unanimous Declaration..."
   ```

2. **Create a poem page:**
   ```bash
   python3 generate_page.py "Poetry" "<h2>Roses are Red</h2><p>Roses are red,<br>Violets are blue,<br>This template is elegant,<br>And historically true.</p>"
   ```

## 🎯 Tips for Best Results

1. **Keep content authentic**: The styling works best with formal or historical content
2. **Use appropriate punctuation**: Period-accurate punctuation enhances the effect
3. **Consider line breaks**: Use `<br>` tags or separate `<p>` elements for proper formatting
4. **Test on different devices**: Always check how your content looks on various screen sizes

## 📞 Support

If you need to modify the template or add new features:
1. Edit `template.html` for structural changes
2. Edit `styles.css` for visual changes
3. Regenerate pages using the Python script
4. Test changes across different browsers and devices

---

*Created with attention to historical authenticity and modern web standards.*