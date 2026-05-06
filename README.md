# Python HTML-to-PDF Resume Generator

A minimalist, highly customizable, and professional Resume / Curriculum Vitae generator built with Python and WeasyPrint. It converts an HTML template directly into a well-formatted PDF file.

## Features
- **Two Themes Included**: Dark Theme and Light Theme.
- **Multilingual Support**: Easily generate versions in multiple languages (e.g., English and Indonesian) simultaneously using the `translations` dictionary.
- **A4 Page Optimized**: CSS `@page` is configured to perfectly fit an A4 canvas without margins or broken layouts.
- **Automated Processing**: Generate your resume instantly using a single Python command.

## Prerequisites

Make sure you have Python installed, along with the `weasyprint` library. WeasyPrint is responsible for rendering the HTML to PDF.

```bash
# It is recommended to use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install WeasyPrint
pip install weasyprint
```

*Note: Depending on your OS, WeasyPrint might require some system-level dependencies (like Pango, Cairo, etc.). Please check the [WeasyPrint installation guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation) if you encounter any issues.*

## Usage

1. Open either `Template-Generate-Resume-Dark-Theme.py` or `Template-Generate-Resume-Light-Theme.py` in your code editor.
2. Update the `translations` dictionary with your personal information, work experience, and education details.
3. You can also edit the `base_html_template` if you want to add or remove sections or tweak the CSS styling.
4. Run the script:

```bash
# For Dark Theme
python Template-Generate-Resume-Dark-Theme.py

# For Light Theme
python Template-Generate-Resume-Light-Theme.py
```

The script will automatically generate the PDF files in your current directory.

## Customization

- **Fonts**: The template uses Google Fonts (`Inter` and `Lora`). You can change this by replacing the `<link>` tag in the HTML head and updating the CSS font-family.
- **Colors**: Change the hex colors in the `<style>` tag to match your personal brand identity.

## License

Feel free to use this template for your own resume, fork it, and modify it as you see fit!
