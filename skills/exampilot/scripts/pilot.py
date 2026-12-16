"""ExamPilot offline lesson compiler. Paths are relative to the caller."""
import base64, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def index(out, *files):
    import fitz
    target = Path(out).resolve()
    images = target.parent / (target.stem + '_pages')
    images.mkdir(exist_ok=False)
    rows = []
    for n, file in enumerate(files, 1):
        src = Path(file).resolve()
        with tempfile.TemporaryDirectory() as tmp:
            pdf = src
            if src.suffix.lower() in ('.ppt', '.pptx'):
                exe = shutil.which('soffice') or shutil.which('libreoffice')
                check(exe, '缺少 LibreOffice，请导出 PDF')
                subprocess.run([exe, '-env:UserInstallation='+(Path(tmp)/'lo').as_uri(),
                    '--headless','--convert-to','pdf','--outdir',tmp,str(src)],check=True,timeout=180)
                pdf = Path(tmp)/(src.stem+'.pdf')
            check(pdf.suffix.lower()=='.pdf', '仅支持 PDF/PPT/PPTX')
            with fitz.open(pdf) as doc:
                for i, p in enumerate(doc,1):
                    k = f'{n}.{i}'
                    pic = images/(k+'.png')
                    p.get_pixmap(matrix=fitz.Matrix(1300/p.rect.width,1300/p.rect.width)).save(pic)
                    txt = p.get_text().strip()
                    rows.append(dict(id=k,file=src.name,num=i,text=txt,image=pic.relative_to(target.parent).as_posix(),
                        review='待核' if len(txt)<30 else '未学'))
    check(rows,'没有可用页')
    target.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')

def build(rows,d,out,base=None):
    pages={p['id']:p for p in rows}
    allowed=set(d['allowed'])
    check(allowed and allowed<=pages.keys() and not allowed.intersection(d['blocked']),'准入页无效或与不考页冲突')
    check(d['cards'] and d['quiz'],'缺讲解或练习')
    check({x['page'] for x in d['cards']}==allowed,'逐页核对讲解范围')
    for x in d['cards']+d['quiz']:
        check(x['page'] in allowed,'题目或讲解超出范围')
        check(not any(w and w in json.dumps(x,ensure_ascii=False) for w in d['ban']),'触发不考关键词')
    for q in d['quiz']:
        a,o,t=q['answer'],q['options'],q['type']
        check(t in d['types'] and t in ['单选','多选','判断'],'题型不符')
        check(len(o)>=2 and len(set(o))==len(o) and a and len(set(a))==len(a)
              and all(type(v)==int and 0<=v<len(o) for v in a)
              and (len(a)>=2 if t=='多选' else len(a)==1)
              and (t!='判断' or len(o)==2),'检查选项与答案')
        a.sort()
    refs={}
    for k in sorted(allowed):
        p=pages[k]
        ref=dict(file=p['file'],num=p['num'])
        if base:
            f=(base/p['image']).resolve()
            check(f.is_relative_to(base) and f.suffix=='.png','图片路径无效')
            ref['src']='data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode()
        else:
            ref['text']=p['text']
        refs[k]=ref
    data={k:d[k] for k in ['course','lesson','cards','quiz']}
    data['refs']=refs
    data['key']=hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()[:20]
    template=(ROOT.parent/'assets/study.html').read_text(encoding='utf8')
    Path(out).write_text(template.replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')

def demo(out):
    rows=[dict(id='1.1',file='示例讲义',num=1,text='完全多重共线性\n\nX₂ = 2X₁\n\n解释变量存在精确线性关系时，设计矩阵不满列秩，系数无法唯一确定。'),
          dict(id='1.2',file='示例讲义',num=2,text='不完全多重共线性\n\nVIFⱼ = 1 / (1 − Rⱼ²)\n\n其他条件不变时，辅助回归的拟合优度越高，方差膨胀越明显。外生性仍成立时，估计保持无偏。')]
    build(rows,read(ROOT/'demo.json'),out)

if __name__=='__main__':
    match sys.argv[1:]:
        case ['index',out,*files] if files: index(out,*files)
        case ['build',idx,lesson,out]: build(read(idx),read(lesson),out,Path(idx).resolve().parent)
        case ['demo',out]: demo(out)
        case _: sys.exit('pilot.py index index.json FILE... | build index.json lesson.json OUT.html | demo OUT.html')
