"""Rebuild figures and PDF, or check local links.

Run: python code/build.py [--check | --figures-only].
Requires NumPy and Matplotlib. PDF compilation also requires Tectonic on PATH.
Tectonic downloads standard TeX resources on first use and caches them.
"""
from pathlib import Path
import argparse, os, re, shutil, subprocess
ROOT = Path(__file__).resolve().parents[1]
LANG = 'fr'
WORK = ROOT/'_build'
WORK.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR', str(WORK/'matplotlib'))
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import numpy as np

def figures():
    out=ROOT/'figures'; out.mkdir(exist_ok=True)
    tr=lambda f,e: e if LANG=='en' else f
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,
                         'axes.spines.top':False,'axes.spines.right':False})
    blue,orange,teal='#23566e','#ad6134','#407e69'
    t=np.linspace(0,6,501); c=np.tanh(t/2)
    fig,axes=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
    axes[0].plot(t,c,color=blue,label='Cohérence c')
    axes[0].plot(t,(1+c)/2,color=orange,ls='--',label='Visibilité originale V')
    axes[0].plot(t,(1+2*c)/3,color=teal,ls=':',label='Poids isotrope w')
    axes[0].set(xlabel='Durée de préparation κT',ylabel='Paramètres sans dimension',ylim=(-.02,1.04))
    axes[0].legend(frameon=False,fontsize=8,loc='lower right')
    axes[1].plot(t,np.sqrt(2)*(1+c),color=orange,ls='--',label='Préparation originale')
    axes[1].plot(t,2*np.sqrt(2)*(1+2*c)/3,color=teal,label='Préparation isotrope')
    axes[1].axhline(2,color='gray',ls=':',label='Seuil CHSH')
    axes[1].set(xlabel='Durée de préparation κT',ylabel='Maximum CHSH du tableau',ylim=(.85,2.92))
    axes[1].legend(frameon=False,fontsize=8,loc='lower right')
    for ax in axes: ax.grid(alpha=.15)
    fig.savefig(out/'relaxation.png',dpi=300); plt.close(fig)
    e=np.linspace(0,1,501); w=1-e
    fig,axes=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
    axes[0].axvspan(0,1-1/np.sqrt(2),color='#dae9ef')
    axes[0].axvspan(1-1/np.sqrt(2),2/3,color='#f3e5d7')
    axes[0].axvspan(2/3,1,color='#e3ece5')
    axes[0].plot(e,2*np.sqrt(2)*w,color=blue,label='CHSH maximal')
    axes[0].plot(e,np.maximum(0,(3*w-1)/2),color=orange,ls='--',label='Concurrence')
    axes[0].axhline(2,color='gray',ls=':')
    axes[0].set(xlabel='Bruit blanc ε',ylabel='CHSH et concurrence',xlim=(0,1),ylim=(-.06,2.95))
    axes[0].legend(frameon=False,fontsize=8)
    delta=np.linspace(0,np.pi/2,501)
    for weight,color,label in [(1.,blue,'w = 1'),(2/3,orange,'w = 2/3'),(0.,teal,'w = 0')]:
        axes[1].plot(np.rad2deg(delta),(1+weight*np.cos(2*delta))/2,color=color,label=label)
    axes[1].axhline(.5,color='gray',ls=':')
    axes[1].set(xlabel='Écart des analyseurs Δ (degrés)',ylabel='P(A = + | B = −)',xticks=[0,22.5,45,67.5,90],ylim=(-.03,1.03))
    axes[1].legend(frameon=False,fontsize=8)
    for ax in axes: ax.grid(alpha=.12)
    fig.savefig(out/'werner_bayes.png',dpi=300); plt.close(fig)

def escape(s):
    return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$',
                    '#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}',
                    '^':r'\textasciicircum{}'}.get(c,c) for c in s)

def inline(s):
    saved=[]
    def hold(t):
        saved.append(t); return f'ZZTOKEN{len(saved)-1}ZZ'
    s=re.sub(r'\\\((.*?)\\\)',lambda m:hold('$'+m[1]+'$'),s)
    s=s.replace('ℓ',hold(r'$\ell$'))
    s=re.sub(r'\x60([^\x60]+)\x60',lambda m:hold(r'{\small\ttfamily '+escape(m[1]).replace('/',r'/\allowbreak{}').replace(r'\_',r'\_\allowbreak{}')+r'}'),s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:hold(r'\href{'+m[2].replace('%',r'\%')+'}{'+inline(m[1])+'}'),s)
    s=escape(s)
    s=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m[1]+'}',s)
    s=re.sub(r'\*([^*]+)\*',lambda m:r'\emph{'+m[1]+'}',s)
    s=re.sub(r'(?<![A-Za-z])([A-Za-zΑ-ω])\\_([A-Za-z0-9½−]+)',r'\1\\textsubscript{\2}',s)
    s=s.replace(r'\_',r'\_\allowbreak{}')
    for i,t in reversed(list(enumerate(saved))): s=s.replace(f'ZZTOKEN{i}ZZ',t)
    return s

def body(source):
    lines=source.splitlines(); out=[]; i=0
    while i<len(lines):
        s=lines[i].strip()
        if not s: i+=1; continue
        if s.startswith('<!--'):
            if 'annexes' in s: out.append(r'\par\bigskip\hrule\bigskip')
            i+=1; continue
        if s=='$$':
            j=i+1
            while j<len(lines) and lines[j].strip()!='$$': j+=1
            latex='\n'.join(lines[i+1:j])
            tag=re.search(r'\\tag\{(\d+)\}',latex)
            latex=re.sub(r'\\tag\{\d+\}','',latex).strip()
            num='('+tag[1]+')' if tag else ''
            if out and out[-1].endswith(r'\par'):
                out[-1] += r'\nopagebreak[4]'
            out.append(r'\par\addvspace{5pt}\noindent\makebox[\linewidth]{\hfill'
                       r'\begin{adjustbox}{max width=.91\linewidth}$\displaystyle '+latex+
                       r'$\end{adjustbox}\hfill\makebox[0pt][r]{\small '+num+
                       r'}}\par\addvspace{7pt}')
            i=j+1;continue
        if s.startswith('!['):
            m=re.match(r'!\[.*?\]\((.+)\)',s)
            out.append(r'\begin{center}\includegraphics[width=\linewidth]{'+m[1]+r'}\end{center}')
            i+=1;continue
        if s.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=lines[i].strip().strip('|').split('|')
                if not all(re.fullmatch(r'[:\- ]+',v) for v in row): rows.append(row)
                i+=1
            n=len(rows[0]); first=.31 if n>=5 else .4
            widths=[first]+[(.93-first)/(n-1)]*(n-1)
            spec=''.join(r'>{\raggedright\arraybackslash}p{'+str(round(w,4))+r'\linewidth}' for w in widths)
            out.append(r'\par\addvspace{7pt}\begingroup\small\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{1.3}\noindent\begin{tabular}{'+spec+'}\\toprule')
            for idx,row in enumerate(rows):
                out.append(' & '.join(inline(v.strip()) for v in row)+r'\\'+(r'\midrule' if idx==0 else ''))
            out.append(r'\bottomrule\end{tabular}\endgroup\par\addvspace{7pt}');continue
        if s.startswith('#'):
            n=len(s)-len(s.lstrip('#')); text=s[n:].strip()
            if n==1: out.append(r'{\LARGE\sffamily\bfseries\color{navy} '+inline(text)+r'\par}\vspace{6pt}')
            elif n==2 and i<6: out.append(r'{\large\sffamily\color{navy} '+inline(text)+r'\par}\vspace{8pt}')
            elif n==2:
                out.append(r'\section*{'+inline(text)+r'}\addcontentsline{toc}{section}{'+inline(text)+'}')
            else: out.append(r'\subsection*{'+inline(text)+'}')
            i+=1;continue
        if s.startswith('~~~'):
            j=i+1
            while j<len(lines) and not lines[j].startswith('~~~'): j+=1
            out.append('\\begin{verbatim}\n'+'\n'.join(lines[i+1:j])+'\n\\end{verbatim}')
            i=j+1;continue
        para=[s];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','$$','|','![','<!--')):
            para.append(lines[i].strip());i+=1
        text=' '.join(para)
        if text.startswith('Christian Revoire'): out.append(r'{\small\sffamily\color{gray} '+inline(text)+r'\par}\vspace{6pt}')
        elif text.startswith('*Figure'): out.append(r'{\small '+inline(text)+r'\par}\vspace{8pt}')
        elif re.match(r'\[\d+\]',text): out.append(r'{\small '+inline(text)+r'\par}')
        else: out.append(inline(text)+'\\par')
    return '\n\n'.join(out)

def check():
    s=(ROOT/'paper.md').read_text(encoding='utf-8')
    numbers=[int(x) for x in re.findall(r'\\tag\{(\d+)\}',s)]
    assert numbers==list(range(1,68)), numbers
    count=0
    for name in ['paper.md','NOTES.md','README.md']:
        p=ROOT/name
        if not p.exists(): continue
        for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            if target.startswith(('https:','http:','#')): continue
            assert (ROOT/target.split('#')[0]).exists(),(name,target)
            count+=1
    print(f'PASS: 67 numbered equations; {count} local links.')

def pdf():
    font_source=Path(matplotlib.get_data_path())/'fonts/ttf'
    (WORK/'fonts').mkdir(exist_ok=True)
    for name in ['DejaVuSerif.ttf','DejaVuSerif-Bold.ttf','DejaVuSerif-Italic.ttf',
                 'DejaVuSans.ttf','DejaVuSans-Bold.ttf','DejaVuSansMono.ttf']:
        shutil.copy2(font_source/name,WORK/'fonts'/name)
    fontdir='fonts/'
    title='Locality and entanglement' if LANG=='en' else 'Localité et intrication'
    preamble=r'''\documentclass[10pt,a4paper]{article}
\usepackage[margin=22mm,top=20mm,bottom=22mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,graphicx,adjustbox,booktabs,array,xcolor,hyperref,fancyhdr}
\graphicspath{{../}}
\setmainfont[Path=FONTDIR,BoldFont=DejaVuSerif-Bold.ttf,ItalicFont=DejaVuSerif-Italic.ttf]{DejaVuSerif.ttf}
\setsansfont[Path=FONTDIR,BoldFont=DejaVuSans-Bold.ttf]{DejaVuSans.ttf}
\setmonofont[Path=FONTDIR]{DejaVuSansMono.ttf}
\definecolor{navy}{HTML}{23566E}
\hypersetup{colorlinks=true,urlcolor=navy,linkcolor=navy,pdftitle={TITLE},pdfauthor={Christian Revoire},bookmarksopen=true}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\scriptsize\sffamily TITLE | v8.3}
\fancyfoot[R]{\scriptsize\sffamily\thepage}
\setlength{\parindent}{0pt}\setlength{\parskip}{5.5pt}
\linespread{1.13}
\emergencystretch=3em
\widowpenalty=10000\clubpenalty=10000
\begin{document}
'''
    tex=preamble.replace('FONTDIR',fontdir).replace('TITLE',title)+body((ROOT/'paper.md').read_text(encoding='utf-8'))+'\n\\end{document}\n'
    (WORK/'paper.tex').write_text(tex,encoding='utf-8')
    executable=shutil.which('tectonic')
    if not executable: raise SystemExit('Install Tectonic to rebuild the PDF; the supplied PDF is ready to read.')
    env=os.environ.copy()
    env.setdefault('TECTONIC_CACHE_DIR',str(WORK/'tectonic_cache'))
    run=subprocess.run([executable,'--keep-logs','--outdir',str(WORK),'paper.tex'],cwd=WORK,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
    (WORK/'compile_output.txt').write_text(run.stdout+'\n'+run.stderr,encoding='utf-8')
    if run.returncode: raise RuntimeError(run.stdout[-1500:]+'\n'+run.stderr[-3000:])
    shutil.copy2(WORK/'paper.pdf',ROOT/'paper.pdf')
    print('PDF: paper.pdf')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--figures-only',action='store_true')
    args=parser.parse_args()
    if args.check: check()
    else:
        figures()
        if not args.figures_only: pdf()
