import os
import nbformat
import mistune
import re

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK_PATH = os.path.join(REPO_DIR, 'sleep_analysis.ipynb')
FINAL_REPORT_PATH = os.path.join(REPO_DIR, '..', 'docs', 'report.html')

def clean_title(text):
    return re.sub(r'#+\s*', '', text).strip()

def compile_notebook_to_html():
    print("Reading notebook...")
    with open(NOTEBOOK_PATH, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
        
    markdown_parser = mistune.create_markdown(escape=False)
    
    html_cells = []
    
    for cell in nb.cells:
        if cell.cell_type == 'markdown':
            rendered = markdown_parser(cell.source)
            if rendered.strip().startswith('<blockquote>'):
                rendered = rendered.replace('<blockquote>', '<div class="callout"><div class="callout-content">')
                rendered = rendered.replace('</blockquote>', '</div></div>')
            html_cells.append(f'<div class="markdown-cell">{rendered}</div>')
            
        elif cell.cell_type == 'code':
            cell_html = []
            
            code_source = cell.source.strip()
            if code_source and not code_source.startswith('# Configure styling') and not code_source.startswith('print('):
                code_html = f"""
                <details class="code-details">
                    <summary>
                        <span class="summary-text">Show Python Implementation</span>
                        <svg class="summary-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </summary>
                    <pre><code class="language-python">{code_source}</code></pre>
                </details>
                """
                cell_html.append(code_html)
                
            outputs_html = []
            for out in cell.outputs:
                if out.output_type == 'stream':
                    text_out = out.text.strip()
                    if text_out:
                        if "WARNING" not in text_out and "loaded successfully" not in text_out:
                            outputs_html.append(f'<pre class="stdout-output"><code>{text_out}</code></pre>')
                elif out.output_type == 'execute_result' or out.output_type == 'display_data':
                    data = out.data
                    if 'text/html' in data:
                        table_html = data['text/html']
                        table_html = table_html.replace('<table border="1" class="dataframe">', '<table class="dataframe">')
                        outputs_html.append(f'<div class="table-container">{table_html}</div>')
                    elif 'image/png' in data:
                        img_b64 = data['image/png']
                        outputs_html.append(f'<div class="plot-container"><img class="plot-image" src="data:image/png;base64,{img_b64}" alt="Sleep Analysis Visualization" /></div>')
                    elif 'text/plain' in data:
                        text_out = data['text/plain'].strip()
                        if not text_out.startswith('<matplotlib') and not text_out.startswith('(<matplotlib'):
                            outputs_html.append(f'<pre class="stdout-output"><code>{text_out}</code></pre>')
                            
            if outputs_html:
                cell_html.append('<div class="outputs-wrapper">' + '\n'.join(outputs_html) + '</div>')
                
            if cell_html:
                html_cells.append('<div class="code-cell">' + '\n'.join(cell_html) + '</div>')
                
    content_html = '\n'.join(html_cells)
    
    # Remove redundant title/headers
    content_html = re.sub(r'<div class="markdown-cell"><h1>Comparative Analysis of Animal Sleep: The &quot;Sleepless Ape&quot; Hypothesis</h1>.*?</div>', '', content_html, flags=re.DOTALL)
    
    # Assemble the final HTML file using normal string replacing to avoid f-string escaping
    template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Sleepless Ape: Comparative Animal Sleep Analysis</title>
    <link href="https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@700;800&family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-canvas: #f8fafc;
            --bg-surface: #ffffff;
            --primary: #4f46e5;
            --primary-light: #e0e7ff;
            --primary-dark: #3730a3;
            --secondary: #0ea5e9;
            --secondary-light: #e0f2fe;
            --text-main: #334155;
            --text-title: #0f172a;
            --text-muted: #64748b;
            --border: #e2e8f0;
            --code-bg: #1e1e2f;
            --success: #10b981;
            --success-light: #d1fae5;
            
            --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
            --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.05), 0 2px 4px -2px rgb(0 0 0 / 0.05);
            --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.04), 0 4px 6px -4px rgb(0 0 0 / 0.04);
            --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.05), 0 8px 10px -6px rgb(0 0 0 / 0.05);
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: var(--bg-canvas);
            color: var(--text-main);
            line-height: 1.7;
            padding-bottom: 80px;
        }

        /* Header / Hero Section */
        header {
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #311042 100%);
            color: #ffffff;
            padding: 90px 20px 80px 20px;
            position: relative;
            overflow: hidden;
            text-align: center;
        }
        
        header::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 8px;
            background: linear-gradient(90deg, var(--secondary) 0%, var(--primary) 50%, #ec4899 100%);
        }

        .header-container {
            max-width: 900px;
            margin: 0 auto;
            position: relative;
            z-index: 10;
        }

        .tag {
            background-color: rgba(255, 255, 255, 0.1);
            color: var(--secondary-light);
            padding: 6px 16px;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            display: inline-block;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.15);
        }

        header h1 {
            font-family: 'Cabinet Grotesk', sans-serif;
            font-size: 3.2rem;
            font-weight: 800;
            line-height: 1.15;
            letter-spacing: -1px;
            margin-bottom: 18px;
        }

        header p {
            font-size: 1.25rem;
            color: #cbd5e1;
            max-width: 700px;
            margin: 0 auto;
            font-weight: 300;
        }

        /* Layout Structure */
        .container {
            max-width: 1350px;
            margin: 40px auto 0 auto;
            padding: 0 25px;
            display: flex;
            gap: 40px;
        }

        .main-content {
            flex: 1;
            max-width: 920px;
        }

        /* Sidebar table of contents */
        .sidebar {
            width: 280px;
            position: sticky;
            top: 40px;
            height: fit-content;
            background-color: var(--bg-surface);
            border-radius: 16px;
            padding: 30px 25px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-md);
        }

        .sidebar h3 {
            font-family: 'Cabinet Grotesk', sans-serif;
            font-size: 1.1rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-title);
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid var(--primary-light);
        }

        .sidebar ul {
            list-style: none;
        }

        .sidebar li {
            margin-bottom: 12px;
        }

        .sidebar a {
            color: var(--text-muted);
            text-decoration: none;
            font-size: 0.95rem;
            font-weight: 500;
            transition: all 0.2s ease;
            display: block;
            padding: 6px 12px;
            border-radius: 8px;
        }

        .sidebar a:hover {
            color: var(--primary);
            background-color: var(--primary-light);
            padding-left: 16px;
        }

        /* Metrics Dashboard */
        .dashboard {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }

        .card {
            background-color: var(--bg-surface);
            border-radius: 16px;
            padding: 24px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-sm);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        .card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background-color: var(--primary);
        }

        .card:nth-child(2)::before { background-color: var(--secondary); }
        .card:nth-child(3)::before { background-color: #ec4899; }
        .card:nth-child(4)::before { background-color: var(--success); }

        .card:hover {
            transform: translateY(-3px);
            box-shadow: var(--shadow-lg);
        }

        .card-val {
            font-family: 'Cabinet Grotesk', sans-serif;
            font-size: 2.1rem;
            font-weight: 800;
            color: var(--text-title);
            margin-bottom: 6px;
            letter-spacing: -0.5px;
        }

        .card-label {
            font-size: 0.8rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-weight: 600;
        }

        /* Scientific Article Content Styling */
        .markdown-cell {
            background-color: var(--bg-surface);
            border-radius: 16px;
            padding: 40px 45px;
            margin-bottom: 30px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-sm);
        }

        .markdown-cell h1, .markdown-cell h2, .markdown-cell h3 {
            font-family: 'Cabinet Grotesk', sans-serif;
            color: var(--text-title);
            margin-top: 30px;
            margin-bottom: 16px;
            font-weight: 700;
        }

        .markdown-cell h1 {
            font-size: 2rem;
            border-bottom: 2px solid var(--border);
            padding-bottom: 12px;
            margin-top: 0;
        }

        .markdown-cell h2 {
            font-size: 1.6rem;
            border-bottom: 1px solid var(--border);
            padding-bottom: 8px;
        }

        .markdown-cell h3 {
            font-size: 1.25rem;
        }

        .markdown-cell p {
            margin-bottom: 20px;
            font-size: 1.05rem;
            color: var(--text-main);
        }

        .markdown-cell ul, .markdown-cell ol {
            margin-left: 25px;
            margin-bottom: 20px;
            font-size: 1.05rem;
        }

        .markdown-cell li {
            margin-bottom: 8px;
        }

        /* Premium Callout Alerts */
        .callout {
            background: linear-gradient(135deg, var(--primary-light) 0%, #e0f2fe 100%);
            border-left: 6px solid var(--primary);
            border-radius: 12px;
            padding: 24px;
            margin: 30px 0;
            box-shadow: var(--shadow-sm);
        }

        .callout-content p {
            margin-bottom: 0 !important;
            font-size: 1.05rem;
            color: var(--primary-dark);
            font-weight: 500;
        }
        
        .callout-content ul {
            margin-bottom: 0 !important;
            margin-top: 10px;
            color: var(--primary-dark);
        }

        /* Collapsible Code Cells */
        .code-cell {
            margin-bottom: 30px;
        }

        .code-details {
            background-color: var(--bg-surface);
            border-radius: 12px;
            border: 1px solid var(--border);
            overflow: hidden;
            box-shadow: var(--shadow-sm);
        }

        .code-details[open] {
            box-shadow: var(--shadow-md);
        }

        .code-details summary {
            padding: 16px 24px;
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text-muted);
            cursor: pointer;
            list-style: none;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #fafbfd;
            user-select: none;
            border-bottom: 1px solid transparent;
        }

        .code-details[open] summary {
            border-bottom: 1px solid var(--border);
        }

        .code-details summary::-webkit-details-marker {
            display: none;
        }

        .summary-chevron {
            width: 18px;
            height: 18px;
            transition: transform 0.2s ease;
        }

        .code-details[open] .summary-chevron {
            transform: rotate(180deg);
        }

        .code-details pre {
            background-color: var(--code-bg);
            padding: 20px 24px;
            overflow-x: auto;
            margin: 0;
        }

        .code-details code {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.85rem;
            color: #f8f8f2;
        }

        /* Outputs Wrapper (Stdout, Plots, Tables) */
        .outputs-wrapper {
            margin-top: 15px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .stdout-output {
            background-color: #f1f5f9;
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 15px 20px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.85rem;
            color: var(--text-main);
            overflow-x: auto;
        }

        /* Plots Containers */
        .plot-container {
            background-color: var(--bg-surface);
            border-radius: 16px;
            padding: 20px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-md);
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 10px 0;
            transition: all 0.3s ease;
        }
        
        .plot-container:hover {
            box-shadow: var(--shadow-xl);
        }

        .plot-image {
            max-width: 100%;
            height: auto;
            border-radius: 8px;
        }

        /* Clean Scientific Tables */
        .table-container {
            width: 100%;
            overflow-x: auto;
            margin: 15px 0;
            border-radius: 12px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-sm);
        }

        table.dataframe {
            border-collapse: collapse;
            width: 100%;
            font-size: 0.9rem;
            background-color: var(--bg-surface);
            color: var(--text-main);
        }

        table.dataframe th {
            background-color: #fafbfd;
            color: var(--text-title);
            font-weight: 600;
            text-align: left;
            padding: 14px 20px;
            border-bottom: 2px solid var(--border);
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        table.dataframe td {
            padding: 12px 20px;
            border-bottom: 1px solid var(--border);
        }

        table.dataframe tr:last-child td {
            border-bottom: none;
        }

        table.dataframe tr:hover {
            background-color: #f8fafc;
        }

        /* Responsive */
        @media (max-width: 1024px) {
            .container {
                flex-direction: column;
            }
            .sidebar {
                width: 100%;
                position: static;
                margin-bottom: 20px;
            }
            header h1 {
                font-size: 2.4rem;
            }
        }
    </style>
</head>
<body>

    <header>
        <div class="header-container">
            <span class="tag">Evolutionary Anthropology</span>
            <h1>The Sleepless Ape</h1>
            <p>Comparative mammalian sleep analysis and testing the human sleep intensity hypothesis</p>
        </div>
    </header>

    <div class="container">
        <div class="sidebar">
            <h3>Structure</h3>
            <ul>
                <li><a href="#1.-Data-Ingestion-&-Cleaning">1. Data Ingestion & Cleaning</a></li>
                <li><a href="#2.-Primary-Analysis:-Sleep-Duration-vs.-Body-Mass">2. Sleep vs. Body Mass</a></li>
                <li><a href="#3.-Explaining-the-Differences:-Splitting-by-Other-Features">3. Splitting by Other Features</a></li>
                <li><a href="#4.-Multivariate-Modeling-&-Hypotheses-testing">4. Multivariate Modeling</a></li>
                <li><a href="#5.-Testing-the-&quot;Sleepless-Ape&quot;-Hypothesis">5. The Sleepless Ape Hypothesis</a></li>
                <li><a href="#6.-Summary-of-Key-Findings">6. Summary of Key Findings</a></li>
                <li><a href="#Appendix:-Data-Sources-&-References">Appendix: Data Sources</a></li>
            </ul>
        </div>

        <div class="main-content">
            <div class="dashboard">
                <div class="card">
                    <div class="card-val">55</div>
                    <div class="card-label">Mammal Species</div>
                </div>
                <div class="card">
                    <div class="card-val">0.9 - 6654 kg</div>
                    <div class="card-label">Body Mass Range</div>
                </div>
                <div class="card">
                    <div class="card-val">9</div>
                    <div class="card-label">Primate Orders</div>
                </div>
                <div class="card">
                    <div class="card-val">-4.23 Hrs</div>
                    <div class="card-label">Human Sleep Deficit</div>
                </div>
            </div>

            <!-- CONTENT_HTML -->
        </div>
    </div>

</body>
</html>
"""
    
    # Write to final report
    os.makedirs(os.path.dirname(FINAL_REPORT_PATH), exist_ok=True)
    with open(FINAL_REPORT_PATH, 'w', encoding='utf-8') as f:
        f.write(template.replace('<!-- CONTENT_HTML -->', content_html))
        
    print(f"\nFinal custom styled premium report saved successfully at: {FINAL_REPORT_PATH}")

if __name__ == '__main__':
    compile_notebook_to_html()
