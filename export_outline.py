"""Export the annotated outline as a single pdfLaTeX source for Overleaf."""

from pathlib import Path
import re
import textwrap


def chapter(match):
    path = Path(match[1] + ".tex")
    return "\n% " + path.name + "\n" + path.read_text().removeprefix("% !TeX root = main.tex\n").rstrip()


source = re.sub(r"\\input\{([^}]+)\}", chapter, Path("main.tex").read_text())
source = source.replace(r"\bibliography{references}", "")
# Embed the 399 x 407 RGB JPEG as a PDF inline image, without shell escape.
image = "\n".join(textwrap.wrap(Path("logo.jpg").read_bytes().hex(), 120))
logo = r"""\resizebox{3cm}{!}{\makebox[399bp][l]{\rule{0pt}{407bp}\pdfliteral{
q 399 0 0 407 0 0 cm BI /W 399 /H 407 /CS /RGB /BPC 8 /F [/AHx /DCT] ID
""" + image + r""">
EI Q
}}}"""
source = source.replace(r"\includegraphics[width=3cm]{logo.jpg}", logo)
Path("thesis-overleaf.tex").write_text(source)
