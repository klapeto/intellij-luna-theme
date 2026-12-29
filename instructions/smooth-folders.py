#!/usr/bin/env python3
"""Give folders with a pixel-stepped outline the smooth one, so they scale well in the IDE.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

The sister's 16 px folder is drawn in whole pixels. The smooth shapes are those of the
maintainer's earlier folder.svg and folder-opened.svg of this repository.
Usage, from the repository root:  python3 instructions/smooth-folders.py [--check]
Changes every icon in images/ that still has the stepped outline; --check only lists them."""
import re,glob,sys
I='src/main/resources/images/';
# silhouettes for clipping internal shadows, moved by (0.5, 0.5)
SIL={'closed': 'm 15.567711,2.5 c -0.229166,0 -0.364332,0.081476 -0.492187,0.1601562 -0.127856,0.07868 -0.244068,0.1733289 -0.363282,0.2792969 -0.238429,0.211936 -0.482464,0.4715893 -0.708984,0.7304688 C 13.550219,4.1876808 13.16732,4.6992187 13.16732,4.6992188 A 0.50005,0.50005 0 0 0 13.067711,5 v 8 c 0,0.82235 0.677651,1.5 1.5,1.5 h 11 1 c 0.82235,0 1.5,-0.67765 1.5,-1.5 V 7 a 0.50005,0.50005 0 0 0 -0.5,-0.5 h -1.5 V 5 a 0.50005,0.50005 0 0 0 -0.5,-0.5 H 20.747399 C 20.638244,4.3509539 20.453648,4.0910919 20.10482,3.6777344 19.886001,3.4184356 19.650424,3.1564563 19.41732,2.9433594 19.300767,2.8368109 19.18694,2.7418148 19.059899,2.6621094 18.932857,2.5824039 18.796878,2.5 18.567711,2.5 Z', 'open': 'm 15.567711,2.5 c -0.229166,0 -0.364332,0.081476 -0.492187,0.1601562 -0.127856,0.07868 -0.244068,0.1733289 -0.363282,0.2792969 -0.238429,0.211936 -0.482464,0.4715893 -0.708984,0.7304688 C 13.550219,4.1876808 13.16732,4.6992187 13.16732,4.6992188 A 0.50005,0.50005 0 0 0 13.067711,5 v 8 c 0,0.82235 0.677651,1.5 1.5,1.5 h 11 a 0.50005,0.50005 0 0 0 0.232422,-0.0625 0.50005,0.50005 0 0 0 0.06055,-0.04687 0.50005,0.50005 0 0 0 0.08984,-0.07031 c 0.327657,-0.392683 0.821521,-1.220504 1.27539,-2.474609 C 27.679785,10.591599 28.067711,8.9356228 28.067711,7 a 0.50005,0.50005 0 0 0 -0.5,-0.5 h -1.5 V 5 a 0.50005,0.50005 0 0 0 -0.5,-0.5 H 20.747399 C 20.638244,4.3509539 20.453648,4.0910919 20.10482,3.6777344 19.886001,3.4184356 19.650424,3.1564563 19.41732,2.9433594 19.300767,2.8368109 19.18694,2.7418148 19.059899,2.6621094 18.932857,2.5824039 18.796878,2.5 18.567711,2.5 Z'}
f=lambda v:f'{v:g}'
def geo(y):
    a=lambda v:f(v+y)
    return dict(
    body=f'm 15.067709,{a(2.5)} h 3 c 0.5,0 1.937779,2 1.937779,2 h 5.062221 v 9 h -11 c -0.554,0 -1,-0.446 -1,-1 v -8 c 0,0 1.5,-2 2,-2 z',
    light=f'M 13.148585,{a(5.897)} 15.196,{a(3.5167)} 17.865258,{a(3.4686)} 19.567709,{a(5.5)} h 5.5',
    front=f'm 16.067709,{a(6.5)} h 10 c 0.554,0 1,0.446 1,1 v 5 c 0,0.554 -0.446,1 -1,1 h -10 c -0.554,0 -1,-0.446 -1,-1 v -5 c 0,-0.554 0.446,-1 1,-1 z',
    ofill=f'M 16.984924,{a(6.6587)} 26.067709,{a(6.5)} c 0.553916,-0.00968 1.159191,0.469364 1,1 l -1.5,5 c 0,0.554 -0.446,1 -1,1 h -8.5 c -0.554,0 -1.103124,-0.455683 -1,-1 l 0.917215,-4.841308 c 0.103124,-0.544317 0.446084,-0.990322 1,-1 z',
    oline=f'm 17.067709,{a(6.5)} h 10 c 0,3.737955 -1.494788,6.394527 -2,7 h -11 l 2,-6 c 0.17519,-0.525571 0.446,-1 1,-1 z')
B0=lambda y:f'm 15.067709,{f(2.5+y)} h 3 l 1.937779,2 h 5.062221 v 9 h -11 l -1,-1 v -8 z'
F0=lambda y:f'm 16.067709,{f(6.5+y)} h 10 c 0.554,0 1,0.446 1,1 v 5 l -1,1 h -10 c -0.554,0 -1,-0.446 -1,-1 v -5 z'
P0=lambda y:f'm 14.567709,{f(2+y)} v 1 h 4 V {f(2+y)} Z'
R0=lambda y:f'M 15.567709,{f(13+y)} V {f(7+y)} h -1 v 6'
LINE='fill:none;stroke:%s;stroke-width:1;stroke-linecap:round;stroke-linejoin:round'
BLACK='fill:#000000;stroke:#000000;stroke-width:1;stroke-linecap:round;stroke-linejoin:round'
def stops(t,i):
    g=re.search(r'<linearGradient[^>]*id="'+re.escape(i)+r'"[^>]*?(/>|>.*?</linearGradient>)',t,re.S)[0]
    s=re.findall(r'stop-color:(#\w+)',g)
    if s:return s
    return stops(t,re.search(r'href="#([^"]+)"',g)[1])
BROWN={'#cc9900','#996600','#cc9933','#c5922c','#9a6701','#b07d17','#c49131','#9a6700'}
used=set()
def grads(k,x1,y1,x2,y2,a,b):
    return f'  <linearGradient id="{k}" x1="{x1}" y1="{f(y1)}" x2="{x2}" y2="{f(y2)}" gradientUnits="userSpaceOnUse">\n   <stop offset="0" style="stop-color:{a}" />\n   <stop offset="1" style="stop-color:{b}" />\n  </linearGradient>\n'
def fix(t,n):
    D='';log=[]
    for y in(0,1):
        G=geo(y)
        E=[m for m in re.finditer(r'[ ]*<(?:path|rect)\b[^>]*?/>\n?',t)]
        # each stepped folder: from its body fill to its stepped outline
        out=t;done=0
        while True:
            i=out.find('d="'+B0(y)+'"')
            if i<0:break
            done+=1;i=out.rfind('<path',0,i);i=out.rfind('\n',0,i)+1
            j=out.find('d="'+P0(y),i);j=out.find('/>',j)+3
            seg=out[i:j];ind=re.match(' *',seg)[0]
            el=re.findall(r'[ ]*<(?:path|rect)\b[^>]*?/>\n',seg);assert ''.join(el)==seg,(n,seg[:300])
            gd=lambda e:(re.search(r'\bd="([^"]*)"',e) or[0,''])[1]
            open_='v -1 m 0,-6 v 6' not in gd(el[-1]);black='fill:#000000' in el[-1]
            if black:
                seg=f'{ind}<path d="{G["body"]}" style="{BLACK}" />\n{ind}<path d="{G["oline"] if open_ else G["front"]}" style="{BLACK}" />\n'
            else:
                c=re.search(r'fill:url\(#([^)]+)\)|fill:(#\w+)',el[-1]);st=stops(t,c[1]) if c[1] else [c[2]]
                if set(st)<=BROWN:
                    k=('o' if open_ else 'c')+str(y);A,Z='url(#outline-back)','url(#outline-front)';used.add(n)
                    if 'outline-back' not in D:
                        D+=grads('outline-back',*((17.111379,12.0384+y,13.383778,5.7528+y) if open_ else (15.598226,7.0518+y,13.558224,4.0087+y)),'#b07d17','#cc9933')
                        D+=grads('outline-front',*((21.227971,13.0217+y,18.032181,8.0102+y) if open_ else (22.067709,12+y,18.032181,8.0102+y)),'#9a6701','#c5922c')
                else:A=Z='url(#%s)'%c[1] if c[1] else c[2];log.append(st)
                L=[]
                for e in el[:-1]:
                    d=gd(e)
                    if d==B0(y):L.append(e.replace(d,G['body']))
                    elif d==f'm 19.567709,{f(5.5+y)} h 5.5':hl=e.replace(d,G['light'])
                    elif re.search(r'x="1[38]\.567709" y="%s"'%f(4+y),e) or d==f'm 14.567709,{f(3+y)} h 4 v 1 h -4 z':pass
                    elif d==F0(y) or d.startswith(f'M 16.984924,{f(6.6586922+y)}'):L.append('@@');L.append(e.replace(d,G['ofill'] if open_ else G['front']))
                    elif d=='m 16.357294,7.5 -1.761419,5.856684':L.append(re.sub('fill:#ffff99','fill:none',e.replace(d,'m 17.067709,7.5 -2,6')))
                    elif d=='m 15.718179,7.5 h 11.34953':L.append(e.replace(d,'m 16.067709,7.5 h 11'))
                    else:L.append(e)
                assert L.count('@@')==1,(n,L)
                L[L.index('@@')]=hl+f'{ind}<path d="{G["body"]}" style="{LINE%A}" />\n'
                seg=''.join(L)+f'{ind}<path d="{G["oline"] if open_ else G["front"]}" style="{LINE%Z}" />\n'
            out=out[:i]+seg+out[j:]
        t=out
        # the front frame drawn over a document or a picture
        for m in list(re.finditer(r'<path\b[^>]*?d="'+re.escape(R0(y))+r'[^>]*?/>',t)):
            e=m[0];done+=1
            if 'fill:#000000' in e:t=t.replace(e,f'<path d="{G["front"]}" style="{BLACK}" />');continue
            c=re.search(r'fill:url\(#([^)]+)\)',e);st=stops(t,c[1])
            if set(st)<=BROWN:
                if 'outline-front' not in D:D+=grads('outline-front',22.067709,12+y,18.032181,8.0102+y,'#9a6701','#c5922c')
                z='url(#outline-front)'
            else:z=f'url(#{c[1]})';log.append(st)
            t=t.replace(e,f'<path d="{G["front"]}" style="{LINE%z}" />')
    if D:t=t.replace(' </defs>',D+' </defs>',1)
    # clip regions of the internal shadows
    def clip(m):
        d,tr=m[1],m[2]
        sil=SIL['open' if re.search(r'8\.43',d) else 'closed']
        return f'<path d="{sil}" transform="{tr} translate(-0.5,-0.5)"'
    t=re.sub(r'<path d="(M 14\.5\d* (?:1\.999|2|2\.001) L[^"]*)" transform="([^"]*)"',clip,t)
    return t,log
if __name__=='__main__':
    k=0
    for p in sorted(glob.glob(I+'**/*.svg',recursive=True)):
        t=open(p,encoding='utf-8').read()
        if not any(x in t for y in(0,1) for x in(P0(y),R0(y))):continue
        k+=1;print(p[len(I):-4])
        if '--check' not in sys.argv:open(p,'w',encoding='utf-8').write(fix(t,p)[0])
    print(k,'with a stepped outline')
