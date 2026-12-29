# The three older pages: every aspect's controls go into a window that a button in a bottom bar opens and closes, as on Drift origin. Element ids are kept.
import re,sys
pg=sys.argv[1]; p='/home/claude/%s/index.html'%pg; s=open('/home/claude/scripts/keep/%s-before-panels.html'%pg,encoding='utf-8').read()
a=s.index('<main class="wrap">')+len('<main class="wrap">'); b=s.index('\n</main>'); body=s[a:b]
styles=re.findall(r'<style>.*?</style>\n',body,flags=re.S); body=re.sub(r'<style>.*?</style>\n','',body,flags=re.S)
k=body.index('</canvas>\n',body.index('<canvas id="pad"'))+10; head,rest=body[:k],body[k:]
parts=re.split(r'(<p class="sub"[^>]*>[^<]*</p>\n)',rest); pre=parts[0]; sec={}; hid={}
for i in range(1,len(parts),2):
    m=re.match(r'<p class="sub"( id="([^"]*)")?>([^<]*)</p>',parts[i]); sec[m.group(3)]=parts[i+1]; hid[m.group(3)]=m.group(2) or ''
i=pre.index('<div class="sp"><button id="space"'); padhint,pre=pre[:i],pre[i:]
def win(id,title,bodyhtml,tid=''):
    return ('<section class="win" id="w-%s" hidden aria-label="%s">\n<div class="win-h"><span%s>%s</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button>'
            '<button type="button" class="win-x" data-win="%s">Close</button></div>\n%s</section>\n')%(id,title,(' id="%s"'%tid) if tid else '',title,id,bodyhtml)
sub=lambda t,i='':'<p class="sub"%s>%s</p>\n'%((' id="%s"'%i) if i else '',t)
lede=re.search(r'<p class="lede">([^<]*)</p>\n',head)
if pg=='drift-field':
    i=pre.index('<div class="ctls">\n  <div><span id="wave-l">'); space,sound=pre[:i],pre[i:]
    about='<p class="dim">Left to right picks a ratio of the base pitch. Higher up, the tone beats faster. Tap a dot to take it away.</p>\n'
    W=[('sound','Sound',sound,''),('space','Space',space,''),('tones','Tones',about+sec['Tones'],'tl-l'),('takes','Takes',sec['Takes'],'tk-l')]
    newlede='Touch the square to place a tone. Tap a dot to take it away.'
else:
    space=pre
    about='<p class="dim">A steady thump, and tones that swell in ratio with it. The beat is the base pitch, many octaves down.</p>\n'
    tones=about+padhint+sec['Tones']+sub('FM')+sec['FM']+sub('Tone volumes','tl-l')+sec['Tone volumes']
    beat=sec['Beat']+sub('Kick')+sec['Drums']
    if pg=='drift-drums':
        W=[('levels','Levels',sec['Mix'],''),('beat','Beat',beat,''),('tones','Tones',tones,''),('space','Space',space,''),('takes','Takes',sec['Takes'],'tk-l')]
    else:
        i=head.index('<div class="mix" role="group" aria-label="Levels">'); j=head.index('</div>\n',i)+7; mix=head[i:j]; head=head[:i]+head[j:]
        W=[('levels','Levels',mix+sec['Mix'],''),('beat','Beat',beat,''),('tones','Tones',tones,''),('space','Space',space,''),('tex','Textures',sec['Textures'],''),('takes','Takes',sec['Takes'],'tk-l')]
    newlede='Touch the square to place a tone.'
    padhint=''
head=head.replace(lede.group(0),'<p class="lede">%s</p>\n'%newlede)
def hint(m):
    t=m.group(0)
    return t if ('id="tl-none"' in t or 'id="engine"' in t) else t.replace('class="dim"','class="dim hint"',1)
wins=re.sub(r'<p class="dim"[^>]*>',hint,''.join(win(*w) for w in W)).replace('<p class="dim hint">Record captures','<p class="dim">Record captures')
bar='<nav id="bar" aria-label="Controls">'+''.join('<button type="button" id="b-%s" data-win="%s" aria-pressed="false" aria-controls="w-%s">%s</button>'%(w[0],w[0],w[0],w[1]) for w in W)+'</nav>\n'
css='''<style>
/* the controls: one window per aspect, opened and closed from a bar that stays at the bottom of the screen, so the square never has to scroll away */
body{padding-bottom:calc(var(--barh,52px) + env(safe-area-inset-bottom,0px))}
#bar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:5px 6px calc(5px + env(safe-area-inset-bottom,0px));background:var(--paper);border-top:1px solid var(--ink)}
#bar button{flex:1 1 auto;font-size:14px;padding:6px 5px;min-height:40px;max-width:6.5rem}
#wins{position:fixed;left:0;right:0;bottom:calc(var(--barh,52px));z-index:19;pointer-events:none}
.win{pointer-events:auto;box-sizing:border-box;max-width:30rem;margin:0 auto;background:var(--paper);border-top:2px solid var(--ink);max-height:46vh;max-height:46dvh;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:0 16px 18px}
.win-h{position:sticky;top:0;z-index:1;display:flex;justify-content:space-between;align-items:center;gap:12px;background:var(--paper);font-weight:bold;padding:6px 0;border-bottom:1px solid var(--rule)}
.win-h span{flex:1}.win-x,.win-q{font-weight:normal;font-size:15px;min-height:36px;padding:4px 10px}.win-q{min-width:36px}
#wins:not(.hints) .hint{display:none}
@media (max-width:379px){#bar button{font-size:13px;padding:6px 3px}}
.win>.sub:first-of-type{margin-top:14px}
h1{font-size:26px;margin-top:12px}
</style>
'''
s=s[:a]+head+''.join(styles)+css+'\n</main>\n<div id="wins">\n'+wins+'</div>\n'+bar+s[b+len('\n</main>'):]
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(pg,x[:70],s.count(x)); s=s.replace(x,y)
rep("  loadTakes();\n","  loadTakes();\n  for(const b of document.querySelectorAll('[data-win]'))b.addEventListener('click',()=>setWin(b.classList.contains('win-x')?'':(winOpen===b.dataset.win?'':b.dataset.win)));\n"
  "  for(const q of document.querySelectorAll('.win-q'))q.addEventListener('click',()=>{hints=!hints;paintWins();touch()});\n"
  "  addEventListener('keydown',e=>{if(e.key==='Escape'&&winOpen)setWin('')});addEventListener('resize',paintWins);paintWins();\n")
rep("function paintCtl(){","/* each aspect's controls live in a window; a button in the bottom bar opens and closes it, one at a time */\n"
  "const WINS=["+','.join("'%s'"%w[0] for w in W)+"];let winOpen='',hints=false;\n"
  "function paintWins(){for(const id of WINS){const on=winOpen===id;$('w-'+id).hidden=!on;$('b-'+id).setAttribute('aria-pressed',on)}$('wins').classList.toggle('hints',hints);for(const q of document.querySelectorAll('.win-q'))q.setAttribute('aria-pressed',hints);document.documentElement.style.setProperty('--barh',$('bar').offsetHeight+'px')}\n"
  "function setWin(id){winOpen=id;paintWins();if(id)$('w-'+id).scrollTop=0;touch()}\nfunction paintCtl(){")
m=re.search(r"const snap=\(\)=>\(\{v:(\d+),",s); assert m; s=s.replace(m.group(0),m.group(0)+"win:winOpen,hints,",1)
i=s.index("if(booted)return;booted=true;"); j=s.index("  colors();paintCtl();",i); assert re.search(r"let s=",s[i:j]),pg
s=s[:j]+"  if(s){if(WINS.includes(s.win))winOpen=s.win;hints=s.hints===true}\n"+s[j:]
rep("' is in the list at the bottom.'","' is in the Takes window.'")
rep(".wrap{max-width:30rem;margin:0 auto;padding:0 16px 48px}",".wrap{max-width:30rem;margin:0 auto;padding:0 16px 10px}")
open(p,'w',encoding='utf-8').write(s); print(pg,'windows:',' '.join(w[1] for w in W),'| bytes',len(s.encode()))
