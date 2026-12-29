import re, pathlib, subprocess, sys

site = pathlib.Path('/workspace/molakhasati/site')
s = (site / 'g2s-chem.html').read_text(encoding='utf-8')


def shot(pid, h=1500):
    m = re.search(r'<section class="pg[^"]*" id="' + pid + r'".*?</section>', s, flags=re.S)
    if not m:
        print("MISS", pid)
        return
    sec = m.group(0)
    html = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<base href="file:///workspace/molakhasati/site/">'
            '<link rel="stylesheet" href="assets/css/fonts.css?v=20261231i">'
            '<link rel="stylesheet" href="assets/css/style.css?v=20261231i">'
            '<style>body{background:#f3f5f9;margin:0;padding:10px}'
            '.article-reader{max-width:760px;margin:0 auto}'
            'section.pg{display:block!important;margin:0 0 14px}</style></head><body>'
            '<div class="article-reader">' + sec + '</div></body></html>')
    f = '/tmp/shot_%s.html' % pid
    pathlib.Path(f).write_text(html, encoding='utf-8')
    out = '/downloads/%s-390.png' % pid
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=2', '--window-size=390,%d' % h,
                    '--screenshot=' + out, 'file://' + f], capture_output=True)
    print(out)


for pid in sys.argv[1:]:
    shot(pid)
