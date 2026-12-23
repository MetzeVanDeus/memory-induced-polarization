"""Build paper/memory-induced-polarization.pdf and .html from paper/main.tex.

Needs two external programs: tectonic (or set TECTONIC=path) and pandoc (or PANDOC=path).
The web edition takes every number from the .aux file of the PDF build, so both agree.
"""
import os, re, shutil, subprocess, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, "paper")
NAME = "memory-induced-polarization"
tectonic, pandoc = os.environ.get("TECTONIC", "tectonic"), os.environ.get("PANDOC", "pandoc")

tmp = tempfile.mkdtemp()
env = dict(os.environ, SOURCE_DATE_EPOCH=os.environ.get("SOURCE_DATE_EPOCH", "1798000000"))
subprocess.run([tectonic, "--keep-intermediates", "--keep-logs", "--outdir", tmp, "main.tex"], cwd=PAPER, check=True, env=env)
log = open(os.path.join(tmp, "main.log"), encoding="utf-8", errors="replace").read()
bad = re.findall(r"LaTeX Warning: (?:Reference|Citation).*undefined.*|Missing character.*|Overfull \\hbox \((?:[1-9]\d|[5-9])\..*", log)
assert not bad, bad
shutil.copy(os.path.join(tmp, "main.pdf"), os.path.join(PAPER, NAME + ".pdf"))

aux = open(os.path.join(tmp, "main.aux"), encoding="utf-8").read()
num = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux))
s = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
s = re.sub(r"\\input\{(generated/\w+)\}", lambda m: open(os.path.join(PAPER, m[1] + ".tex"), encoding="utf-8").read(), s)
s = re.sub(r"(?m)^%.*\n", "", s)


def equation(m):
    key, body = m[1], m[2].strip()
    return f"\\hypertarget{{{key}}}{{}}\n\\[\n{body}\\qquad\\text{{({num[key]})}}\n\\]"


s = re.sub(r"\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}", equation, s, flags=re.S)
assert "\\begin{equation}" not in s
for envname, title in [("theorem", "Theorem"), ("lemma", "Lemma"), ("proposition", "Proposition"), ("definition", "Definition")]:
    def head(m):
        extra = f" ({m[1]})" if m[1] else ""
        return f"\\begin{{statement}}\n\\hypertarget{{{m[2]}}}{{}}\\textbf{{{title} {num[m[2]]}{extra}.}} "
    s = re.sub(r"\\begin\{%s\}(?:\[([^\]]*)\])?\\label\{([^}]+)\}" % envname, head, s)
    assert f"\\begin{{{envname}}}" not in s, envname
    s = s.replace(f"\\end{{{envname}}}", "\n\\end{statement}")
s = re.sub(r"\\newtheorem.*|\\theoremstyle.*|\\renewcommand\{\\thetheorem\}.*", "", s)


def lists(m):                                      # keep the labels (i), (a), ... that the text refers to
    return re.sub(r"\\item\[([^\]]*)\]", r"\n\n\\textbf{\1} ", m[1]) + "\n\n"


s = re.sub(r"\\begin\{enumerate\}(\s*\\item\[.*?)\\end\{enumerate\}", lists, s, flags=re.S)

count = {"sec": "0", "sub": 0}


def heading(m):
    if m[1] == "section":
        count["sec"] = num[m[4]] if m[4] else str(int(count["sec"]) + 1)
        count["sub"] = 0
        number = count["sec"]
    else:
        count["sub"] += 1
        number = f"{count['sec']}.{count['sub']}"
    return f"\\{m[1]}{{{number}. {m[2]}}}" + (m[3] or "")


s = re.sub(r"\\(section|subsection)\{([^}]*)\}(\\label\{([^}]+)\})?", heading, s)
# MathML renderers need explicit space after operator names
s = re.sub(r"\\(ln|sin|cos|tan|sinh|cosh|tanh|sinc|Real|Imag)(\^(?:\d|\{[^}]*\}))?(?![A-Za-z(^}{])\s*", lambda m: f"\\{m[1]}{m[2] or ''}\\,", s)
s = re.sub(r"(?<=[A-Za-z0-9)\s])\\(Real|Imag|ln|tanh|sinh)(?=[\\(^])", r"\\,\\\1", s)
s = re.sub(r"\\caption\{", "\\\\caption{@@", s)
for kind, word in [("fig", "Figure"), ("tab", "Table")]:       # numbers in captions, in order of labels
    for key in re.findall(r"\\label\{(%s:[^}]+)\}" % kind, s):
        end = s.index("\\label{%s}" % key)
        at = s.rindex("\\caption{@@", 0, end)
        s = s[:at] + f"\\caption{{\\textbf{{{word} {num[key]}.}} " + s[at + 11:]
s = re.sub(r"\\eqref\{([^}]+)\}", lambda m: f"\\href{{\\#{m[1]}}}{{({num[m[1]]})}}", s)
s = re.sub(r"\\ref\{([^}]+)\}", lambda m: f"\\href{{\\#{m[1]}}}{{{num[m[1]]}}}", s)
s = s.replace("$\\square$", "◻").replace("\\bibliographystyle{unsrt}\n\\bibliography{references}", "\\section{References}")
css = """<style>
html{background:#fff} body{max-width:46rem;margin:2rem auto;padding:0 1rem;font:1.05rem/1.6 Georgia,'Times New Roman',serif;color:#191919;background:#fff}
h1,h2,h3{line-height:1.25} h1.title{font-size:1.7rem} .author,.date{color:#555;margin:.3rem 0}
.abstract{background:#f6f6f6;padding:.8rem 1.2rem} .abstract-title{font-weight:bold}
.statement{border-left:3px solid #0072B2;padding:.1rem 0 .1rem 1rem;margin:1.2rem 0}
math[display=block]{overflow-x:auto;overflow-y:hidden;padding:.3rem 0} img{max-width:100%;height:auto}
table{border-collapse:collapse;margin:1rem auto;display:block;overflow-x:auto;width:max-content;max-width:100%}
th,td{padding:.2rem .7rem;border-bottom:1px solid #ddd} figcaption,caption{font-size:.92rem;color:#444;text-align:left}
a{color:#005a8d} #TOC{font-size:.95rem} #TOC ul{list-style:none;padding-left:1rem}
</style>"""
src, head = os.path.join(tmp, "web.tex"), os.path.join(tmp, "head.html")
open(src, "w", encoding="utf-8").write(s)
open(head, "w", encoding="utf-8").write(css)
subprocess.run([pandoc, src, "-f", "latex", "-t", "html5", "-s", "--mathml", "--toc", "--toc-depth=1", "--citeproc",
                "--bibliography", os.path.join(PAPER, "references.bib"), "--default-image-extension=.svg", "--embed-resources",
                "--resource-path", os.path.join(ROOT, "figures"), "-H", head, "--metadata", "lang=en",
                "--metadata", "link-citations=true", "-o", os.path.join(PAPER, NAME + ".html")], check=True)
html = open(os.path.join(PAPER, NAME + ".html"), encoding="utf-8").read()
ids = set(re.findall(r'id="([^"]+)"', html))
missing = {h for h in re.findall(r'href="#([^"]+)"', html) if h not in ids}
assert not missing, missing
assert "@@" not in html and "\\ref" not in html
shutil.rmtree(tmp)
print("built", NAME + ".pdf and .html;", len(num), "labels")
