import re,sys
base='/tmp/claude-0/-home-user-prova-claude/28117a8a-5f58-5be6-8483-71bef30eda1b/scratchpad/build/'
src=open(base+'lez/eserciziario_v1.html').read()
src=src[:src.index('<h2>Risultati per il controllo</h2>')]
frag={}
for n in '12345':
    parts=re.split(r'<!--(\d\.\d+)-->',open(base+f'svol2/{n}.html').read())
    for k in range(1,len(parts),2): frag[parts[k]]=parts[k+1].strip()

def fix_math(t,light=False):
    # matrici/determinanti in linea -> formula a sé
    def rep(m):
        b=m.group(1)
        if m.start()>0 and t[m.start()-1]=='(' : return m.group(0)
        if (re.search(r'\\begin\{(pmatrix|vmatrix|array)\}',b) and len(b)>45) or len(b)>80 or ('\\frac' in b and len(b)>55) or ('\\boxed' in b and len(b)>30):
            if light and not re.search(r'\\begin\{(pmatrix|vmatrix|array)\}',b): return m.group(0)
            return '\\['+b+'\\]'
        return m.group(0)
    return re.sub(r'\\\((.+?)\\\)',rep,t,flags=re.S)

def conv_svol(body):
    body=body.replace('<span class="why">','<span class="perche">')
    body=body.replace('table class="tab"','table class="riass"')
    body=re.sub(r'<b class="pas">(.*?)</b>',r'<b>\1</b>',body,flags=re.S)
    out=[];intro=[]
    blocks=re.split(r'(<p class="dom">.*?</p>)',body,flags=re.S)
    cur=None
    def emit_par(p):
        # spezza i <br> in righe separate
        m=re.match(r'<p>(.*)</p>$',p.strip(),re.S)
        if not m: return [fix_math(p)]
        pieces=[x.strip() for x in re.split(r'<br>\s*',m.group(1)) if x.strip()]
        res=[]
        pieces2=[]
        for x in pieces:
            if len(x)<260: pieces2.append(x); continue
            toks=re.split(r'(\\\(.+?\\\)|\\\[.+?\\\])',x,flags=re.S)
            cur=''
            for t in toks:
                if t.startswith('\\(') or t.startswith('\\['): cur+=t; continue
                sub=re.split(r'(?<=[.;])\s+(?=[A-ZÀÈÉÌÒÙ<(•])',t)
                for j,u in enumerate(sub):
                    if j>0 and cur.strip(): pieces2.append(cur.strip()); cur=''
                    cur+=(' ' if j>0 else '')+u
            if cur.strip(): pieces2.append(cur.strip())
        pieces=pieces2
        for x in pieces:
            cls='punto'
            light=False
            if x.startswith('•'): x=x[1:].strip(); cls='punto elenco'; light=True
            res.append(f'<p class="{cls}">'+fix_math(x,light)+'</p>')
        return res
    for b in blocks:
        b=b.strip()
        if not b: continue
        if b.startswith('<p class="dom">'):
            t=re.match(r'<p class="dom">(.*)</p>',b,re.S).group(1)
            if '→' in t:
                left,right=t.split('→',1)
            else: left,right=t,''
            left=left.strip().rstrip(':').strip()
            right=right.strip()
            if cur is not None: out.append('</div>')
            out.append('<div class="blocco">')
            out.append(f'<p class="dtit">{fix_math(left)}</p>')
            if right: out.append(f'<p class="rif"><b>Come si fa</b>: {fix_math(right)}</p>')
            cur=1
        else:
            pars=re.findall(r'<p>.*?</p>|<table.*?</table>|\\\[.*?\\\]',b,flags=re.S)
            for p in pars:
                (out if cur else intro).extend(emit_par(p) if p.startswith('<p>') else [p])
    if cur: out.append('</div>')
    return '\n'.join(intro),'\n'.join(out)

html=['''<section class="frontespizio">
<div class="titolo">Eserciziario di Geometria<br>un esercizio per ogni tipo</div>
<p class="sottotitolo" style="text-align:center;font-size:1.1em">Esercizi presi dalle prove d'esame del Prof. Bruno A. Cifra (dal 2022-23 al 2025-26)<br>svolti passo passo, seguendo la Guida all'esame</p>
<div class="box">
<p><b>Come è fatto.</b> Per ogni esercizio trovi prima il <i>testo dell'esame</i>, in corsivo. Subito dopo c'è lo <b style="color:#c55a11;text-decoration:underline">SVOLGIMENTO</b>,
diviso per domande. Per ogni domanda la riga <span style="color:#2f6fc0;font-style:italic">«Come si fa»</span> ti dice quale sezione della <b>Guida all'esame</b> seguire; poi i conti
sono scritti <b>un passaggio per riga</b>, con gli stessi <b>passi numerati</b> della guida (Passo 1, Passo 2, …). I <b>risultati finali sono incorniciati</b>.</p>
<p><b>Consiglio di studio.</b> Copri lo svolgimento con un foglio, prova da solo seguendo la guida e scopri lo svolgimento solo alla fine per controllare.</p>
<p><b>Tipi usciti una sola volta.</b> Per questi l'unico esercizio esistente è quello già svolto nella guida: rifallo coprendo la soluzione. Sono: sfera di minimo
volume tangente a due rette sghembe (13/1/2023), luogo dei centri (10/7/2023), sfere tangenti a tre piani (16/6/2023), sfera tangente in un punto e a un altro piano
(16/2/2024), sfere con asse diametrale (14/6/2024), due sfere tangenti (16/7/2024), cilindro (13/1/2025), base ortonormale (14/6/2024), matrici \\(2\\times2\\) (16/6/2023),
affinità con due rette unite (13/1/2023), parabola da fuoco e vertice (13/10/2025).</p>
<p><b>Nota.</b> Ogni risultato è stato <b>ricontrollato al computer</b>.</p>
</div></section>''']
for sec in re.split(r'(?=<h2>)',src)[1:]:
    h2=re.match(r'<h2>(.*?)</h2>',sec).group(1)
    html.append(f'<section class="appello gruppo"><div class="titolo">{h2}</div>')
    for m in re.finditer(r'<div class="box es"><div class="tit"><span class="check"></span>(.*?)</div>\s*(.*?)<p class="guida">(.*?)</p></div>',sec,re.S):
        tit,testo,guida=m.groups()
        num,data,tipo=[x.strip() for x in tit.split('·',2)]
        testo=re.sub(r'^<p>|</p>$','',testo.strip())
        intro,body=conv_svol(frag[num])
        html.append(f'''<div class="esblocco"><div class="esbox"><p class="eshead">✏️ Esercizio {num} <span>· prova del {data} · {tipo}</span></p>
<div class="esercizio"><span class="num">{num})</span><div class="testo"><p>{testo}</p></div></div></div>
<p class="svolg-head"><b class="label">SVOLGIMENTO</b></p>
{intro}
<div class="svolg2">
{body}
</div></div>''')
    html.append('</section>')
out='\n'.join(html)
out=re.sub(r'\\\]\s*([.,;:])[ \t]*', lambda m: m.group(1)+'\\] ', out)
out=re.sub(r'<p class="punto">\s*</p>','',out)
def tail(m):
    txt=m.group(1).strip()
    if not txt: return m.group(0)
    txt=txt.replace('✓','}\\checkmark\\text{')
    return '\\quad\\text{'+txt+'}\\]</p>'
out=re.sub(r'\\\]\s*([^<\\]{1,25})</p>', tail, out)
out=out.replace('\\text{}','')
open(base+'ripe/eserciziario_riepilogo.html','w').write(out)
