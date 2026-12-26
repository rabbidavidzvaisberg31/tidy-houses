"""Makes the privacy page and the help page from plain text: python3 pages.py"""
import html,re
CSS="body{font:17px/1.55 -apple-system,system-ui,sans-serif;max-width:42rem;margin:0 auto;padding:2.5rem 1.25rem 4rem;color:#23211e;background:#fbfaf7}h1{font-size:2rem;line-height:1.15;margin:0 0 .4rem}h2{font-size:1.15rem;margin:2rem 0 .3rem}p{margin:.4rem 0}a{color:#1f5f8b;overflow-wrap:anywhere}@media(prefers-color-scheme:dark){body{color:#ece8e0;background:#1c1b19}a{color:#8cc4ea}}"
def page(src,out,title,foot):
    L=[l.strip() for l in open(src)];b=[f'<h1>{html.escape(title)}</h1>'];n=0
    for i,l in enumerate(L[1:]):
        if not l:continue
        e=re.sub(r'(https://[^\s]+)',r'<a href="\1">\1</a>',html.escape(l));head=len(l)<48 and not l.endswith('.') and not l.startswith('Last changed') and i+2<len(L) and L[i+2]!=''
        b.append(f'<h2>{e}</h2>' if head else f'<p>{e}</p>')
    open(out,'w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>My House: {html.escape(title)}</title><style>{CSS}</style><body>{"".join(b)}<p style="margin-top:2.5rem">{foot}</p></body></html>\n')
page('web/PRIVACY.txt','site/privacy.html','Privacy','<a href="./">Back to the game</a> &nbsp; <a href="support.html">Help</a>')
page('web/HELP.txt','site/support.html','Help','<a href="./">Back to the game</a> &nbsp; <a href="privacy.html">Privacy</a>')
