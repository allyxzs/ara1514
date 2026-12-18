
import json,sys
from .core import analyze,demo_data,chart_svg
from .server import serve
VERSION="ara1514 1.0.0"
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in argv:
        i=argv.index("--lang"); lang=argv[i+1] if i+1<len(argv) else "en"; del argv[i:i+2]
    if not argv or argv[0] in ("-h","--help"):
        print("Usage: ara1514 demo | audit <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"); return 0
    cmd=argv[0]
    if cmd=="--version": print(VERSION); return 0
    if cmd=="serve": serve(); return 0
    if cmd=="grafico":
        svg=chart_svg()
        if len(argv)>1: open(argv[1],"w",encoding="utf-8").write(svg)
        else: sys.stdout.write(svg)
        return 0
    if cmd=="demo": print(json.dumps(analyze(demo_data()),ensure_ascii=False,indent=2)); return 0
    if cmd=="audit":
        if len(argv)<2: print("missing JSON file",file=sys.stderr); return 2
        with open(argv[1],encoding="utf-8") as f: data=json.load(f)
        print(json.dumps(analyze(data),ensure_ascii=False,indent=2)); return 0
    print(f"unknown command: {cmd}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
