# Drift origin: every aspect's controls go into a window that a button in a bottom bar opens and closes. Element ids are kept, so the script's bindings still hold.
import re,sys
p='/home/claude/drift-origin/index.html'; s=open(p,encoding='utf-8').read()
def at(m,start=0):
    i=s.index(m,start); assert s.count(m)==1,(m,s.count(m)); return i
A=at('<div class="mix" role="group" aria-label="Levels">'); A2=s.index('</div>\n',A)+7
B0=at('<p class="dim">Across is pitch'); B=at('<style>\n.ctls{display:flex'); Bs=s.index('</style>\n',B)+9
C=at('<div class="sp"><button id="space"'); D=at('<p class="sub">Beat</p>'); E=at('<p class="sub">Drums</p>'); F=at('<style>\n#ring{'); Fs=s.index('</style>\n',F)+9
G=at('<p class="sub">Textures</p>'); H=at('<p class="sub">Tones</p>'); I=at('<p class="sub">FM</p>'); J=at('<p class="sub">Mix</p>'); K=at('<style>\n#tl{'); Ks=s.index('</style>\n',K)+9
L=at('<p class="sub" id="tl-l">Tone volumes</p>'); M=at('<p class="sub" id="tk-l">Takes</p>'); N=at('<p class="dim" id="engine"'); O=at('\n</main>')
assert Bs==C and Fs==G and Ks==L, (Bs,C,Fs,G,Ks,L)
mix=s[A:A2]; padhint_org=s[B0:B]; style2=s[B:Bs]; space=s[C:D]; beat=s[D:E]; drums=s[E:F]; style3=s[F:Fs]; tex=s[G:H]; tones=s[H:I]; fm=s[I:J]; mixchk=s[J:K]; style4=s[K:Ks]; tonevol=s[L:M]; takes=s[M:N]; engine=s[N:O]
i=padhint_org.index('<div class="ctls">'); padhint,orgctl=padhint_org[:i],padhint_org[i:]
def drop(block,head):
    assert block.count(head)==1,head; return block.replace(head,'',1)
def win(id,title,body,tid=''):
    return ('<section class="win" id="w-%s" hidden aria-label="%s">\n<div class="win-h"><span%s>%s</span><button type="button" class="win-x" data-win="%s">Close</button></div>\n%s</section>\n'
            %(id,title,(' id="%s"'%tid) if tid else '',title,id,body))
wins=''.join([
 win('levels','Levels',mix+drop(mixchk,'<p class="sub">Mix</p>\n')),
 win('beat','Beat',drop(beat,'<p class="sub">Beat</p>\n')+drums.replace('<p class="sub">Drums</p>','<p class="sub">Kick</p>')),
 win('tones','Tones',padhint+drop(tones,'<p class="sub">Tones</p>\n')+fm+tonevol),
 win('origin','Origin',orgctl),
 win('space','Space',space),
 win('tex','Textures',drop(tex,'<p class="sub">Textures</p>\n')),
 win('takes','Takes',drop(takes,'<p class="sub" id="tk-l">Takes</p>\n')+engine+'\n','tk-l')])
bar='<nav id="bar" aria-label="Controls">'+''.join('<button type="button" id="b-%s" data-win="%s" aria-pressed="false" aria-controls="w-%s">%s</button>'%(i,i,i,t) for i,t in
   (('levels','Levels'),('beat','Beat'),('tones','Tones'),('origin','Origin'),('space','Space'),('tex','Textures'),('takes','Takes')))+'</nav>\n'
css='''<style>
/* the controls: one window per aspect, opened and closed from a bar that stays at the bottom of the screen, so the square never has to scroll away */
body{padding-bottom:calc(var(--barh,52px) + env(safe-area-inset-bottom,0px))}
#bar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:5px 6px calc(5px + env(safe-area-inset-bottom,0px));background:var(--paper);border-top:1px solid var(--ink)}
#bar button{flex:1 1 auto;font-size:14px;padding:6px 5px;min-height:40px;max-width:6.5rem}
#wins{position:fixed;left:0;right:0;bottom:calc(var(--barh,52px));z-index:19;pointer-events:none}
.win{pointer-events:auto;box-sizing:border-box;max-width:30rem;margin:0 auto;background:var(--paper);border-top:2px solid var(--ink);max-height:54vh;max-height:54dvh;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:0 16px 18px}
.win-h{position:sticky;top:0;z-index:1;display:flex;justify-content:space-between;align-items:center;gap:12px;background:var(--paper);font-weight:bold;padding:6px 0;border-bottom:1px solid var(--rule)}
.win-x{font-weight:normal;font-size:15px;min-height:36px;padding:4px 10px}
.win>.sub:first-of-type{margin-top:14px}
</style>
'''
head=s[:A]+s[A2:B0]          # title, lede, top buttons, beat line, the square
head=head.replace('<p class="lede">A steady thump, tones that swell in ratio with it, and a stream of slaps and drips on a Euclidean rhythm. Touch the square to place a tone. Drag the small square to move the origin.</p>',
                  '<p class="lede">Touch the square to place a tone. Drag the small square to move the origin. The buttons at the bottom open the controls.</p>')
assert 'The buttons at the bottom open the controls' in head
s2=head+style2+style3+style4+css+'\n</main>\n<div id="wins">\n'+wins+'</div>\n'+bar+s[O+len('\n</main>'):]
# script: the windows
a="  loadTakes();\n"; assert s2.count(a)==1
s2=s2.replace(a,a+"  for(const b of document.querySelectorAll('[data-win]'))b.addEventListener('click',()=>setWin(b.classList.contains('win-x')?'':(winOpen===b.dataset.win?'':b.dataset.win)));\n"
  "  addEventListener('keydown',e=>{if(e.key==='Escape'&&winOpen)setWin('')});addEventListener('resize',paintWins);paintWins();\n")
a="function paintCtl(){"; assert s2.count(a)==1
s2=s2.replace(a,"/* each aspect's controls live in a window; a button in the bottom bar opens and closes it, one at a time */\n"
  "const WINS=['levels','beat','tones','origin','space','tex','takes'];let winOpen='';\n"
  "function paintWins(){for(const id of WINS){const on=winOpen===id;$('w-'+id).hidden=!on;$('b-'+id).setAttribute('aria-pressed',on)}document.documentElement.style.setProperty('--barh',$('bar').offsetHeight+'px')}\n"
  "function setWin(id){winOpen=id;paintWins();if(id)$('w-'+id).scrollTop=0;touch();go()}\n"+a)
a="const snap=()=>({v:3,"; assert s2.count(a)==1; s2=s2.replace(a,"const snap=()=>({v:3,win:winOpen,")
a="tLen=int('tLen',0,LENS.length-1,tLen);"; assert s2.count(a)==1; s2=s2.replace(a,a+"if(WINS.includes(s.win))winOpen=s.win;")
s2=s2.replace(":root{/* plan: the same plain page as Drift field. Times for words, mono for numbers, link blue for anything that sounds. One square to touch, then short groups of controls, nothing hidden. */",
              ":root{/* plan: the same plain page as Drift field. Times for words, mono for numbers, link blue for anything that sounds. One square to touch that stays on screen, and a bar of buttons that open the controls, one window at a time. */")
s2=s2.replace(".wrap{max-width:30rem;margin:0 auto;padding:0 16px 48px}",".wrap{max-width:30rem;margin:0 auto;padding:0 16px 10px}")
open(p,'w',encoding='utf-8').write(s2); print('panels written',len(s2.encode()))
