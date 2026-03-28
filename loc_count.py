#!/usr/bin/env python3
"""LOC counter — lines of code by language, blank, comment."""
import sys, os
COMMENT = {".py":"#",".js":"//",".ts":"//",".go":"//",".rs":"//",".c":"//",".cpp":"//",".java":"//",".rb":"#",".sh":"#"}
EXT_LANG = {".py":"Python",".js":"JavaScript",".ts":"TypeScript",".go":"Go",".rs":"Rust",".c":"C",".cpp":"C++",".java":"Java",".rb":"Ruby",".sh":"Shell",".md":"Markdown",".html":"HTML",".css":"CSS"}
def count_file(path):
    ext = os.path.splitext(path)[1]; comment_char = COMMENT.get(ext)
    code = blank = comment = 0
    try:
        with open(path, errors="ignore") as f:
            for line in f:
                s = line.strip()
                if not s: blank += 1
                elif comment_char and s.startswith(comment_char): comment += 1
                else: code += 1
    except: pass
    return code, blank, comment
def cli():
    path = sys.argv[1] if len(sys.argv)>1 else "."
    langs = {}
    for root, _, files in os.walk(path):
        if "/.git" in root or "/node_modules" in root: continue
        for f in files:
            ext = os.path.splitext(f)[1]; lang = EXT_LANG.get(ext)
            if not lang: continue
            c, b, cm = count_file(os.path.join(root, f))
            e = langs.setdefault(lang, [0,0,0]); e[0]+=c; e[1]+=b; e[2]+=cm
    print(f"{'Language':<15} {'Code':>8} {'Blank':>8} {'Comment':>8} {'Total':>8}")
    print("-"*52); tc=tb=tcm=0
    for lang, (c,b,cm) in sorted(langs.items(), key=lambda x:-x[1][0]):
        print(f"{lang:<15} {c:>8} {b:>8} {cm:>8} {c+b+cm:>8}"); tc+=c; tb+=b; tcm+=cm
    print("-"*52); print(f"{'TOTAL':<15} {tc:>8} {tb:>8} {tcm:>8} {tc+tb+tcm:>8}")
if __name__=="__main__": cli()
