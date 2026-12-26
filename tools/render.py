# SPDX-License-Identifier: MIT
"""Build the two reading editions from this manuscript's LaTeX subset.

Run after pdfLaTeX. The .aux file supplies the PDF's numbering. Unsupported
structures should fail the build instead of disappearing from the paper.
"""
import base64
from datetime import datetime
import html
import json
from pathlib import Path
import re
import subprocess

source = Path("paper.tex").read_text()
aux = Path("build/paper.aux").read_text()
labels = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M))
cites = dict(re.findall(r"^\\bibcite\{(\w+)\}\{(\d+)\}", aux, re.M))
title = re.search(r"\\bfseries (.+)\}", source)[1].replace(r"\\", " ")
author = re.search(r"\\author\{(.+)\}", source)[1]
revision = re.search(r"\\date\{\\small (.+)\}", source)[1].replace(r"\enspace$\cdot$\enspace ", "· ")
site = "https://jayantakumar.github.io/online-voting-limited-feedback/"
repo = "https://github.com/jayantakumar/online-voting-limited-feedback"
license_url = "https://creativecommons.org/licenses/by/4.0/"
published = datetime.strptime(revision.split(" · ")[0], "%d %B %Y").date()
description = ("How does adversarial feedback affect online voting? With two voters, "
               "a second hidden observation doubles the leading term of welfare distortion.")
body = source.split(r"\maketitle", 1)[1].split(r"\end{document}", 1)[0]
BT = chr(96)
equations = []
macros = {"SW": r"\mathrm{SW}", "SC": r"\mathrm{SC}", "OPT": r"\mathrm{OPT}",
          "ALG": r"\mathrm{ALG}", "UW": "U", "E": r"\mathbb{E}",
          "Pr": r"\mathbb{P}", "eps": r"\varepsilon", "ind": r"\mathbf{1}"}


def make_figure():
    tikz, = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", body, re.S)
    tex = (r"\def\pgfsysdriver{pgfsys-dvisvgm.def}\documentclass[11pt,tikz,border=9pt]{standalone}\usepackage{lmodern}"
           r"\begin{document}" + "\n" + tikz + "\n" + r"\end{document}")
    Path("build/attack.tex").write_text(tex)
    subprocess.run(["latex", "-no-shell-escape", "-interaction=batchmode", "-halt-on-error",
                    "-output-directory=build", "build/attack.tex"], check=True)
    subprocess.run(["dvisvgm", "--no-fonts", "--exact", "--output=build/attack.svg",
                    "build/attack.dvi"], check=True)
    svg = Path("build/attack.svg").read_text()
    # Keep the background legible under GitHub's dark theme.
    svg = svg[svg.index("<svg "):]
    box = re.search(r"viewBox=['\"]([^'\"]+)", svg)[1].split()
    rect = '<rect x="{}" y="{}" width="{}" height="{}" fill="white"/>'.format(*box)
    svg = svg.replace(">", ">\n" + rect, 1)
    # dvisvgm can serialize independent glyph paths in different orders.
    # Normalize the definitions only. Painted elements keep their original order.
    before, defs = svg.split("<defs>", 1)
    paths, after = defs.split("</defs>", 1)
    lines = paths.strip().splitlines()
    if all(line.startswith("<path id=") and line.endswith("/>") for line in lines):
        svg = before + "<defs>\n" + "\n".join(sorted(lines)) + "\n</defs>" + after
    credit = f"<title>Two-bloc attack</title><desc>Figure by {html.escape(author)}, CC BY 4.0. {license_url}</desc>"
    svg = svg.replace("<defs>", credit + "\n<defs>", 1)
    Path("build/attack.svg").write_text(svg)
    return base64.b64encode(svg.encode()).decode()


def group(text, start):
    """Read one balanced argument, ignoring escaped braces."""
    if text[start] != "{":
        raise ValueError(text[start:])
    depth = 1
    for j in range(start+1, len(text)):
        if text[j-1] != "\\":
            depth += (text[j] == "{") - (text[j] == "}")
        if not depth:
            return text[start+1:j], j+1
    raise ValueError(text[start:])


def math_tex(tex):
    tex = re.sub(r"\\([A-Za-z]+)", lambda m: macros.get(m[1], m[0]), tex.strip())
    while match := re.search(r"\\(floor|ceil|pos|avg)\{", tex):
        arg, end = group(tex, match.end()-1)
        cmd = match[1]
        if cmd == "avg":
            sub, end = group(tex, end)
            result = r"\langle " + arg + r"\rangle_{" + sub + "}"
        elif cmd == "pos":
            result = r"\left[" + arg + r"\right]_+"
        else:
            result = "\\l" + cmd + " " + arg + "\\r" + cmd + " "
        tex = tex[:match.start()] + result + tex[end:]
    return tex.strip()


def anchor(key):
    if key.startswith("eq:"):
        return "equation-" + labels[key]
    return key.lower().replace(":", "-")


def article_metadata():
    """Keep the citation, search result, and visible byline in sync."""
    article = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": title,
        "name": title,
        "description": description,
        "author": {"@type": "Person", "name": author},
        "datePublished": published.isoformat(),
        "inLanguage": "en",
        "url": site,
        "mainEntityOfPage": site,
        "isAccessibleForFree": True,
        "creativeWorkStatus": "Working paper",
        "license": license_url,
        "encoding": {"@type": "MediaObject", "encodingFormat": "application/pdf",
                     "contentUrl": site + "paper.pdf"},
    }
    return json.dumps(article, ensure_ascii=False, indent=2).replace("<", r"\u003c")


def render_math(page):
    # Pre-render to native MathML. No external files or runtime scripts needed.
    js = """
    const k = require('./build/reader/node_modules/katex');
    const input = JSON.parse(require('fs').readFileSync(0, 'utf8'));
    console.log(JSON.stringify(input.map(([tex,displayMode]) => {
      try {
        return k.renderToString(tex,{output:'mathml',displayMode,strict:'ignore',throwOnError:true});
      } catch (error) { console.error(tex, error.message); process.exit(1); }
    })));
    """
    run = subprocess.run(["node", "-e", js], input=json.dumps(equations), text=True,
                         stdout=subprocess.PIPE, check=True)
    rendered = json.loads(run.stdout)
    return re.sub(r"@@math(\d+)@@", lambda m: rendered[int(m[1])], page)


token = re.compile(r"\$([^$]+)\$|\\(emph|texttt|href|eqref|ref|cite)(?:\[([^\]]+)\])?\{([^{}]+)\}"
                   r"(?:\{([^{}]+)\})?")


class Reader:
    def __init__(self, web):
        self.web = web
        self.out = []
        self.toc = []
        self.anchors = set()
        self.links = set()
        self.sec = self.sub = self.claim = self.item = 0
        self.list_type = None

    def mark(self, key):
        name = anchor(key)
        if name in self.anchors:
            raise ValueError("Duplicate anchor " + name)
        self.anchors.add(name)
        if self.web:
            return f'<span class="target" id="{name}"></span>'
        return f'<a name="{name}"></a>\n\n'

    def link(self, key, text):
        name = anchor(key)
        self.links.add(name)
        if self.web:
            return f'<a href="#{name}">{text}</a>'
        return f'[{text}](#{name})'

    def math(self, tex, display=False, number=None):
        expanded = math_tex(tex)
        if self.web:
            equations.append((expanded, display))
            return f"@@math{len(equations)-1}@@"
        # GitHub escapes a trailing backslash at a line break even in math
        # fences. Keep alignment separators inside a line, and avoid HTML
        # entity handling for literal comparisons in inline code spans.
        expanded = expanded.replace("<", r"\lt ").replace(">", r"\gt ")
        if display:
            expanded = " ".join(expanded.splitlines())
            tag = r"\tag{" + number + "}" if number else ""
            return f"{BT*3}math\n{expanded}{tag}\n{BT*3}"
        return "$" + BT + expanded + BT + "$"

    def plain(self, text):
        text = text.replace(r"\_", "_").replace(r"\quad", " ").replace("~", " ")
        text = text.replace("--", "–").replace(BT*2, "“").replace("''", "”")
        if "\\" in text or "$" in text:
            raise ValueError("Unhandled TeX in prose: " + text)
        return html.escape(text, quote=False) if self.web else text

    def inline(self, text):
        parts, pos = [], 0
        for m in token.finditer(text):
            parts.append(self.plain(text[pos:m.start()]))
            expr, cmd, note, arg, extra = m.groups()
            if expr:
                value = self.math(expr)
            elif cmd == "emph":
                inner = self.inline(arg)
                if self.web:
                    value = f"<em>{inner}</em>"
                else:
                    # A closing emphasis marker immediately after inline math
                    # can make GitHub merge the next formula with this one.
                    value = inner if "$" in arg else f"*{inner}*"
            elif cmd == "texttt":
                inner = self.plain(arg)
                value = f"<code>{inner}</code>" if self.web else BT + inner + BT
            elif cmd == "href":
                if not arg.startswith("https://"):
                    raise ValueError(arg)
                label = self.plain(extra)
                value = (f'<a href="{html.escape(arg)}">{label}</a>' if self.web
                         else f"[{label}]({arg})")
            elif cmd == "cite":
                refs = [self.link("bib-"+k, cites[k]) for k in arg.split(",")]
                if note:
                    refs.append(self.plain(note))
                value = "&#91;" + ", ".join(refs) + "&#93;"
            else:
                label = labels[arg]
                value = self.link(arg, f"({label})" if cmd == "eqref" else label)
            parts.append(value)
            pos = m.end()
        parts.append(self.plain(text[pos:]))
        return "".join(parts)

    def heading(self, key, title, level=2):
        mark = self.mark(key)
        link = self.link(key, title)
        if self.web:
            self.toc.append(f'<li class="l{level}">{link}</li>')
            self.out.append(f"{mark}<h{level}>{title}</h{level}>")
        else:
            self.toc.append(("  " if level == 3 else "") + "- " + link)
            self.out.append(mark + "#"*level + " " + title)

    def paragraph(self, text):
        if text:
            value = self.inline(text)
            self.out.append(f"<p>{value}</p>" if self.web else value)

    def display(self, content, label):
        number = labels[label] if label else None
        mark = self.mark(label) if label else ""
        formula = self.math(content, True, number)
        if self.web:
            tag = f'<span class="num">({number})</span>' if number else ""
            formula = f'<div class="display"><div class="scroll">{formula}</div>{tag}</div>'
        self.out.append(mark + formula)

    def illustration(self, lines, kind):
        raw = "\n".join(lines)
        caption = mark = ""
        if kind != "center":
            key = re.search(r"\\label\{([^}]+)\}", raw)[1]
            mark = self.mark(key)
            desc = self.inline(re.search(r"\\caption\{(.+)\}", raw)[1])
            tag = f"{kind.title()} {labels[key]}."
            caption = (f"<figcaption><strong>{tag}</strong> {desc}</figcaption>"
                       if self.web else f"**{tag}** {desc}")
        if kind == "figure":
            alt = "The incumbent changes from candidate 1 to 3 to 4, then stays at 4."
            value = (f'<img alt="{alt}" src="data:image/svg+xml;base64,{diagram}">'
                     if self.web else f"![{alt}](attack.svg)")
        else:
            rows = [[self.inline(x.strip()) for x in s[:-2].split("&")]
                    for s in lines if s.endswith(r"\\")]
            if len(rows)<2 or any(len(row) != len(rows[0]) for row in rows):
                raise ValueError(raw)
            if self.web:
                value = '<div class="scroll"><table>'
                for i, row in enumerate(rows):
                    cell = "td" if i else "th"
                    value += "<tr>" + "".join(f"<{cell}>{x}</{cell}>" for x in row) + "</tr>"
                value += "</table></div>"
            else:
                rows.insert(1, ["---"]*len(rows[0]))
                value = "\n".join("| " + " | ".join(row) + " |" for row in rows)
        self.out.append(mark + (f"<figure>{value}{caption}</figure>" if self.web
                                else value + "\n\n" + caption))

    def build(self):
        lines = iter(s.strip() for s in body.splitlines())
        skip = {"", r"\begingroup", r"\endgroup", r"\small", r"\end{abstract}",
                r"\end{thebibliography}", r"\raggedright\setlength{\itemsep}{1pt}"}
        for line in lines:
            if line in skip:
                continue
            if line == r"\begin{abstract}":
                self.heading("abstract", "Abstract")
                continue
            if line.startswith(r"\begin{thebibliography}"):
                self.heading("references", "References")
                continue
            if bib := re.fullmatch(r"\\bibitem\{(.+)\}", line):
                parts = []
                for part in lines:
                    if not part:
                        break
                    parts.append(part)
                mark = self.mark("bib-" + bib[1])
                label = cites[bib[1]]
                entry = self.inline(" ".join(parts))
                self.out.append(mark + (f'<p class="bib"><b>[{label}]</b> {entry}</p>'
                                        if self.web else f"**&#91;{label}&#93;** {entry}"))
                continue
            m = re.search(r"\\label\{([^}]+)\}$", line)
            label = m[1] if m else ""
            if m:
                line = line[:m.start()]
            if section := re.fullmatch(r"\\(section|subsection)\{(.+)\}", line):
                if section[1] == "section":
                    self.sec += 1
                    self.sub = 0
                else:
                    self.sub += 1
                number = str(self.sec) + (f".{self.sub}" if self.sub else "")
                if label and labels[label] != number:
                    raise ValueError(label)
                key = label or "section-" + number.replace(".", "-")
                self.heading(key, number + "  " + self.inline(section[2]), 3 if self.sub else 2)
            elif line.startswith(r"\paragraph{"):
                subtitle, end = group(line, len(r"\paragraph"))
                name = self.inline(subtitle)
                self.out.append(f"<h4>{name}</h4>" if self.web else f"#### {name}")
                self.paragraph(line[end:].strip())
            elif line in (r"\[", r"\begin{equation}", r"\begin{align*}"):
                end = r"\]" if line == r"\[" else line.replace("begin", "end")
                parts = []
                for part in lines:
                    if part == end:
                        break
                    parts.append(part)
                else:
                    raise ValueError("Unterminated display")
                if "align" in line:
                    parts = [r"\begin{aligned}", *parts, r"\end{aligned}"]
                self.display("\n".join(parts), label)
            elif figure := re.match(r"\\begin\{(table|figure|center)\}", line):
                block = []
                for part in lines:
                    if part == r"\end{" + figure[1] + "}":
                        break
                    block.append(part)
                self.illustration(block, figure[1])
            elif env := re.fullmatch(r"\\begin\{(\w+)\}(?:\[(.*)\])?", line):
                kind, note = env.groups()
                if kind in ("itemize", "enumerate"):
                    self.list_type = "ul" if kind == "itemize" else "ol"
                    self.item = 0
                    if self.web:
                        self.out.append(f"<{self.list_type}>")
                elif kind == "proof":
                    name = self.inline(note or "Proof")
                    self.out.append(f'<div class="proof"><h4>{name}</h4>' if self.web
                                    else f"**{name}.**")
                elif kind in ("remark", "theorem", "lemma", "corollary", "proposition"):
                    self.claim += 1
                    if label and labels[label] != str(self.claim):
                        raise ValueError(label)
                    mark = self.mark(label or f"claim-{self.claim}")
                    name = f"{kind.title()} {self.claim}"
                    if note:
                        name += " (" + self.inline(note) + ")"
                    self.out.append(mark + (f'<section class="claim"><h4>{name}</h4>'
                                            if self.web else f"#### {name}"))
                else:
                    raise ValueError(line)
            elif end := re.fullmatch(r"\\end\{(\w+)\}", line):
                kind = end[1]
                if kind in ("itemize", "enumerate"):
                    if self.web:
                        self.out.append(f"</li></{self.list_type}>")
                    self.list_type = None
                elif kind == "proof":
                    self.out.append('<div class="qed">□</div></div>' if self.web else "□")
                elif kind in ("remark", "theorem", "lemma", "corollary", "proposition"):
                    if self.web:
                        self.out.append("</section>")
                else:
                    raise ValueError(line)
            elif item := re.fullmatch(r"\\item(?:\[(.+?)\])? (.+)", line):
                self.item += 1
                prefix = item[1]
                text = self.inline(item[2])
                if self.web:
                    style = ' style="list-style:none"' if prefix else ""
                    self.out.append(("</li>" if self.item>1 else "") + f"<li{style}>"
                                    + (f"<b>{prefix}</b> " if prefix else "") + text)
                else:
                    lead = f"{self.item}." if self.list_type == "ol" else "-"
                    self.out.append((f"**{prefix}**" if prefix else lead) + " " + text)
            else:
                if label:
                    raise ValueError("Unexpected label: " + label)
                self.paragraph(line)

        missing = self.links.union(map(anchor, labels)) - self.anchors
        if missing:
            raise ValueError(f"Missing anchors {missing}")
        contents = "\n".join(self.toc)
        article = "\n\n".join(self.out)
        if self.web:
            layout = Path("tools/reader.html").read_text()
            page = (layout.replace("@@TITLE@@", html.escape(title))
                    .replace("@@AUTHOR@@", html.escape(author))
                    .replace("@@SITE@@", site)
                    .replace("@@REPO@@", repo)
                    .replace("@@LICENSE@@", license_url)
                    .replace("@@DATE@@", published.strftime("%Y/%m/%d"))
                    .replace("@@DESCRIPTION@@", html.escape(description))
                    .replace("@@SCHEMA@@", article_metadata())
                    .replace("@@MIT@@", Path("LICENSES/MIT.txt").read_text().strip())
                    .replace("@@BYLINE@@", html.escape(author + " · " + revision))
                    .replace("@@CONTENTS@@", contents).replace("@@PAPER@@", article))
            page = render_math(page)
            # GitHub Pages passes the included HTML through Liquid.
            if "{{" in page or "{%" in page or "@@" in page:
                raise ValueError("Unresolved template marker or Liquid expression in the HTML")
            return page
        return (f"# {title}\n\n{author} · {revision}\n\n"
                f"[Read online]({site}) · [PDF](paper.pdf) · [HTML for download](paper.html) · [LaTeX](paper.tex)"
                " · [Review notes](REVIEW.md)\n\n"
                f"## Contents\n\n{contents}\n\n{article}\n")


if __name__ == "__main__":
    diagram = make_figure()
    markdown = Reader(False).build()
    reader = Reader(True)
    webpage = reader.build()
    Path("build/paper.md").write_text(markdown)
    Path("build/paper.html").write_text(webpage)
    print(f"{reader.claim} statements, {len(reader.anchors)} anchors, "
          f"{len(cites)} references, {len(equations)} math expressions.")
