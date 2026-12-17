"""Run from any directory. Rebuild only in a temporary copy of a clean Git snapshot."""
import argparse, csv, hashlib, os, subprocess, sys, tempfile
from pathlib import Path
from shutil import copy2
if not __debug__ or os.getenv('PYTHONOPTIMIZE'):
    raise SystemExit('Disable Python optimisation to run assertions.')
root=Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser()
parser.add_argument('--inputs',type=Path,help='directory with IT2a-n.txt, ZL3b-n.txt and optionally book2.txt')
args=parser.parse_args()
def run(*cmd,folder='.'):
    print('+',folder,*cmd,flush=True)
    subprocess.run(cmd,cwd=tmp/folder,check=True)
def compare(a,b):
    if (tmp/a).read_bytes()!=(root/b).read_bytes():raise ValueError(f'difference: {a} versus {b}')
def rerun(n,programs,files):
    path=f'experiments/{n}'
    for prog in programs:run(sys.executable,prog+'.py',folder=path)
    for name in files:compare(path+'/'+name+'.tsv',path+'/'+name+'.tsv')
    print(n,len(files),'TSVs matched')
with tempfile.TemporaryDirectory() as work:
    tmp=Path(work)
    tracked=subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0')
    for file in filter(None,tracked):
        (tmp/file).parent.mkdir(exist_ok=True,parents=True)
        copy2(root/file,tmp/file)
    for script in ['scripts/check.py','scripts/check_sections.py','experiments/261/pairs.py','experiments/264/check_archive.py','results/265-283/check.py']:
        run(sys.executable,script)
    rerun(378,['run','check'],'catalog herbal joint parallels positions q20'.split())
    raw=bool(args.inputs)
    book=raw and (args.inputs/'book2.txt').exists()
    if raw:
        (tmp/'work').mkdir(exist_ok=True)
        for row in (root/'experiments/421/inputs.sha256').read_text().splitlines():
            digest,name=row.split()
            if name=='book2.txt' and not book:continue
            f=args.inputs/name
            if hashlib.sha256(f.read_bytes()).hexdigest()!=digest:raise ValueError(name)
            for loc in (['experiments/421'] if name=='book2.txt' else ['experiments/421','work','data']):
                copy2(f,tmp/loc/name)
        run(sys.executable,'experiments/review/anchors.py','data','recount.tsv')
        compare('recount.tsv','experiments/review/loci.tsv')
        run(sys.executable,'experiments/261/verify.py','data')
        run('bash','experiments/264/run.sh')
        for f in 'by_sheet label_test repeat_test sensitivity validation workshop'.split():
            compare('work/264/'+f+'.tsv','results/v1/'+f+'.tsv')
        run(sys.executable,'results/265-283/check.py','work/264/observations.tsv')
        rerun(340,['extract','check','echo','leaf'],'controls echo leaf_cases leaf_echo openings summary'.split())
        run(sys.executable,'experiments/review/memory.py','experiments/340/tokens.tsv')
        run(sys.executable,'-c','import prepare; prepare.manuscript()',folder='experiments/421')
        run(sys.executable,'joint.py',folder='experiments/421')
        for f in ['pairs','joint_number']:compare('experiments/421/'+f+'.tsv','experiments/421/'+f+'.tsv')
        if book:
            run(sys.executable,'-c',"import prepare; prepare.canon('book2.txt')",folder='experiments/421')
            compare('experiments/421/canon.tsv','experiments/421/canon.tsv')
    rerun(421,['analyze'],'anchors baseline cells completion fit folds heldout inventory profile shuffle units'.split())
    print('PASS. Raw IVTFF:',bool(raw),'Arabic excerpt:',bool(book),'Frozen selections: 378, 421 page assignments.')
