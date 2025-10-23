# Extarct table from PDF

# Download the Ghostscript executable for Windows from the official site:
# 🔗 https://ghostscript.com/releases/gsdnld.html

# Install it (e.g., C:\Program Files\gs\gs10.04.0\).
# Add it to PATH so Camelot can find it:

# Go to System Properties → Advanced → Environment Variables

# Edit your Path variable → Add:
# C:\Program Files\gs\gs10.04.0\bin
# C:\Program Files\gs\gs10.04.0\lib
# Save and restart your terminal.

# Verify installation:
# gswin64c --version
# You should see a version number (e.g., 10.04.0).

# pip install tk
# pip install camelot-py

import camelot 
tables = camelot.read_pdf('file:///C:/Users/Ashut/Downloads/sampleJdPdf.pdf', pages='1')
tables.export('foo.csv', f='csv', compress=True)  # Exports to foo.csv.zip
tables[0].to_csv('foo.csv')  # Exports the first table to foo.csv