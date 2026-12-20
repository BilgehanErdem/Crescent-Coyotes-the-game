"""Builds ../index.html from template.html and chars.json (the animation table is inlined)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, "template.html"), encoding="utf-8").read()
c = open(os.path.join(here, "chars.json"), encoding="utf-8").read()
open(os.path.join(here, "..", "index.html"), "w", encoding="utf-8").write(t.replace("__CHARS__", c))
print("index.html written")
