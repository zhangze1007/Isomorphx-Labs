import subprocess, sys, os, tempfile

ROOT = r'C:\Users\fucha\.gemini\antigravity\scratch\umdac_datathon_2026'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
BIN = CHROME if os.path.exists(CHROME) else EDGE

jobs = [('slides_v3', 'Sigma_IsoMorph_X_Slides.pdf'), ('dashboard_v2', 'Sigma_IsoMorph_X_Dashboard.pdf')] if len(sys.argv) < 2 else [(sys.argv[1], sys.argv[2])]

for name, out in jobs:
    src = os.path.join(ROOT, name + '.html')
    pdf = os.path.join(ROOT, out)
    prof = tempfile.mkdtemp()
    res = subprocess.run([BIN, '--headless=new', '--disable-gpu', f'--user-data-dir={prof}', '--no-pdf-header-footer',
                          '--virtual-time-budget=8000', f'--print-to-pdf={pdf}', 'file:///' + src.replace('\\', '/')],
                         capture_output=True, text=True, timeout=180)
    if res.returncode != 0:
        print('FAIL', name, res.stdout, res.stderr)
        sys.exit(res.returncode)
    print('OK', pdf, os.path.getsize(pdf))
