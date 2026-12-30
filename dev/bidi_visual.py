#!/usr/bin/env python3
"""bidi_visual.py - proves, in a real browser, that every dir="ltr" run renders in logical order.

For each element with dir="ltr" (isolate spans, formula blocks) the page walks its
characters, reads their client rects, groups them per visual line and checks that the
left-to-right order on each line matches the logical order of that line. Any mismatch
means the run is being reordered inside its own isolate.

Usage: python3 bidi_visual.py site/g2s-math.html [more files]
Exit code 1 if any run is reordered.
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

JS = r"""
<script>
window.addEventListener('load', function(){
  var out=[];
  document.querySelectorAll('[dir="ltr"]').forEach(function(el, idx){
    var walker=document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, nodes=[];
    while((n=walker.nextNode())) nodes.push(n);
    var chars=[];
    nodes.forEach(function(node){
      for(var i=0;i<node.data.length;i++){
        var ch=node.data[i];
        if(/\s/.test(ch)) continue;
        var r=document.createRange(); r.setStart(node,i); r.setEnd(node,i+1);
        var rects=r.getClientRects();
        if(!rects.length) continue;
        chars.push({ch:ch, x:rects[0].left, y:Math.round(rects[0].top/3)});
      }
    });
    var lines={};
    chars.forEach(function(c,i){ (lines[c.y]=lines[c.y]||[]).push({ch:c.ch,x:c.x,order:i}); });
    var bad=0, sample=null;
    Object.keys(lines).forEach(function(y){
      var line=lines[y].slice().sort(function(a,b){return a.x-b.x;});
      var visual=line.map(function(c){return c.ch;}).join('');
      var logical=lines[y].slice().sort(function(a,b){return a.order-b.order;}).map(function(c){return c.ch;}).join('');
      if(visual!==logical){ bad++; if(!sample) sample={visual:visual, logical:logical}; }
    });
    if(bad) out.push({idx:idx, text:el.textContent.slice(0,70), bad:bad, sample:sample});
  });
  var pre=document.createElement('pre'); pre.id='bidi-report';
  pre.textContent=JSON.stringify(out);
  document.body.innerHTML=''; document.body.appendChild(pre);
});
</script>
"""


def check_once(path):
    src = pathlib.Path(path).read_text(encoding="utf-8")
    src = re.sub(r"<script.*?</script>", "", src, flags=re.S)
    src = src.replace("<head>", '<head><base href="file://%s/">' % pathlib.Path(path).resolve().parent, 1)
    src = src.replace("</body>", JS + "</body>", 1)
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    tmp.write(src)
    tmp.close()
    dom = subprocess.run(
        ["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
         "--disable-dev-shm-usage", "--no-first-run", "--disable-extensions",
         "--virtual-time-budget=8000", "--window-size=390,1200", "--dump-dom",
         "file://" + tmp.name],
        capture_output=True, text=True).stdout
    m = re.search(r'<pre id="bidi-report">(.*?)</pre>', dom, flags=re.S)
    if not m:
        return None
    txt = m.group(1).replace("&quot;", '"').replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return json.loads(txt)


def check(path, retries=1):
    """يفحص صفحة، وبيعيد مرة واحدة لو الصفحة مارجعتش تقرير (مش عشان نتيجة حمراء)."""
    for _ in range(retries + 1):
        res = check_once(path)
        if res is not None:
            return res
    return None


def main():
    total = 0
    for f in sys.argv[1:]:
        bad = check(f)
        if bad is None:
            print(f"{f}: no report (page did not run)")
            total += 1
            continue
        if bad:
            total += len(bad)
            print(f"\n== {f}: {len(bad)} reordered run(s)")
            for item in bad[:20]:
                print(f"  {item['text']!r}")
                print(f"    visual : {item['sample']['visual']!r}")
                print(f"    logical: {item['sample']['logical']!r}")
        else:
            print(f"{f}: all dir=ltr runs render in logical order")
    print(f"\nTOTAL reordered runs {total}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
