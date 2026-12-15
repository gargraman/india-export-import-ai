#!/usr/bin/env python3
"""
render_flow.py — turn a list of trade steps into a coloured, labelled, interactive HTML flow (stdlib only).

USAGE
  python3 render_flow.py flow.json -o flow.html            # artifact-ready page (publish as-is)
  python3 render_flow.py flow.json -o flow.html --standalone  # adds <!doctype html> wrapper for local opening
  python3 render_flow.py flow.json -o flow.html --no-glossary # skip glossary tooltips
  python3 render_flow.py flow.json --root /path/to/skill      # where references/ lives (default: script's parent)
Exit codes: 0 ok, 2 invalid input (message on stderr).

INPUT (JSON)
  {"title": "First export",                 # short name, 2-4 words (becomes the page <title>)
   "subtitle": "Merchant exporter, sea, LC", # optional one-liner
   "steps": [ STEP, ... ]}                   # at least one
  STEP = {"title": str,                      # required
          "type": "step|gate|decision|warning|done",   # default "step"
          "actor": "you|bank|customs|govt|cb|buyer|supplier|carrier",  # default "you"
          "detail": str, "time": str,        # optional
          "docs": [str, ...],                # optional: documents needed at this step
          "warn": ["W-02", ...],             # optional: IDs from references/COMMON_MISTAKES.md
          "branches": [                      # type=decision only: 1-3 branches
             {"label": "Yes", "steps": [STEP, ...]}, ...]}   # branch steps may not contain decisions
  Actor meaning: you = the trader; bank = AD bank / lender; customs = Customs/ICEGATE officers;
  govt = DGFT, GST, regulators (BIS, FSSAI...); cb = customs broker / freight forwarder;
  buyer; supplier; carrier = shipping line / airline / courier / transporter.
  Type meaning: step = an action; gate = do not move on until this is true; decision = a fork;
  warning = a known trap; done = the finish line.

OUTPUT
  One self-contained page: inline CSS + JS, no external scripts (Google Fonts with system fallback).
  Labels: step number, actor chip, time, documents, W-ID badges (title from COMMON_MISTAKES.md),
  branch labels. Interactions: collapse/expand cards, tap/hover glossary terms (from GLOSSARY.md,
  first match per card) for meaning + analogy, tap an actor in the legend to focus its steps.
  Light/dark aware, phone width, all input text HTML-escaped.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ACTORS = {
    "you": "You",
    "bank": "Bank",
    "customs": "Customs",
    "govt": "Govt / regulator",
    "cb": "Broker / forwarder",
    "buyer": "Buyer",
    "supplier": "Supplier",
    "carrier": "Carrier",
}
TYPES = ("step", "gate", "decision", "warning", "done")
TYPE_EYEBROW = {"gate": "Don't move on until", "warning": "Watch out", "done": "Finish line", "decision": "Decision"}
WID_RE = re.compile(r"^W-\d{2,3}$")
MAX_BRANCHES = 3


class FlowError(ValueError):
    """Invalid flow input."""


# ---------------------------------------------------------------- reference parsing

def _cells(line: str) -> list[str]:
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return []
    return [c.strip() for c in line[1:-1].split("|")]


def _plain(md: str) -> str:
    """Strip light markdown (backticks, bold, links) from a table cell."""
    md = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    return md.replace("`", "").replace("**", "").strip()


def load_glossary(path: Path) -> dict[str, dict]:
    """Return {alias: {"term", "full", "meaning", "analogy"}} from the 5-column tables of GLOSSARY.md."""
    out: dict[str, dict] = {}
    if not path.is_file():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        c = _cells(line)
        if len(c) != 5 or c[0] in ("Term", "") or set(c[0]) <= set("-: "):
            continue
        term = _plain(c[0])
        entry = {"term": term, "full": _plain(c[1]), "meaning": _plain(c[2]), "analogy": _plain(c[3]).strip('"“”')}
        for alias in (a.strip() for a in term.split(" / ")):
            if alias and alias not in out:
                out[alias] = entry
    return out


def load_warnings(path: Path) -> dict[str, dict]:
    """Return {"W-02": {"mistake", "fix"}} from COMMON_MISTAKES.md rows."""
    out: dict[str, dict] = {}
    if not path.is_file():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        c = _cells(line)
        if len(c) >= 6 and WID_RE.match(c[0]):
            out[c[0]] = {"mistake": _plain(c[3]), "fix": _plain(c[5])}
    return out


# ---------------------------------------------------------------- validation

def validate(flow: object, known_w: dict[str, dict] | None = None) -> dict:
    if not isinstance(flow, dict):
        raise FlowError("top level must be a JSON object with 'title' and 'steps'")
    if not isinstance(flow.get("title"), str) or not flow["title"].strip():
        raise FlowError("'title' is required (a short name, 2-4 words)")
    steps = flow.get("steps")
    if not isinstance(steps, list) or not steps:
        raise FlowError("'steps' must be a non-empty list")
    _validate_steps(steps, "steps", depth=0, known_w=known_w or {})
    return flow


def _validate_steps(steps: list, where: str, depth: int, known_w: dict) -> None:
    for i, s in enumerate(steps, 1):
        at = f"{where}[{i}]"
        if not isinstance(s, dict):
            raise FlowError(f"{at}: each step must be an object")
        if not isinstance(s.get("title"), str) or not s["title"].strip():
            raise FlowError(f"{at}: 'title' is required")
        typ = s.setdefault("type", "step")
        if typ not in TYPES:
            raise FlowError(f"{at}: unknown type {typ!r}; use one of {', '.join(TYPES)}")
        actor = s.setdefault("actor", "you")
        if actor not in ACTORS:
            raise FlowError(f"{at}: unknown actor {actor!r}; use one of {', '.join(ACTORS)}")
        for key in ("detail", "time"):
            if key in s and not isinstance(s[key], str):
                raise FlowError(f"{at}: '{key}' must be text")
        for key in ("docs", "warn"):
            if key in s and (not isinstance(s[key], list) or not all(isinstance(x, str) for x in s[key])):
                raise FlowError(f"{at}: '{key}' must be a list of text")
        for w in s.get("warn", []):
            if not WID_RE.match(w):
                raise FlowError(f"{at}: warning id {w!r} must look like W-02")
            if known_w and w not in known_w:
                raise FlowError(f"{at}: {w} is not in references/COMMON_MISTAKES.md")
        if typ == "decision":
            if depth >= 1:
                raise FlowError(f"{at}: decisions can nest only one level deep; flatten this branch")
            br = s.get("branches")
            if not isinstance(br, list) or not 1 <= len(br) <= MAX_BRANCHES:
                raise FlowError(f"{at}: a decision needs 1-{MAX_BRANCHES} 'branches'")
            for j, b in enumerate(br, 1):
                if not isinstance(b, dict) or not isinstance(b.get("label"), str) or not b["label"].strip():
                    raise FlowError(f"{at}.branches[{j}]: needs a 'label'")
                bs = b.setdefault("steps", [])
                if not isinstance(bs, list):
                    raise FlowError(f"{at}.branches[{j}]: 'steps' must be a list")
                _validate_steps(bs, f"{at}.branches[{j}].steps", depth + 1, known_w)
        elif "branches" in s:
            raise FlowError(f"{at}: only type 'decision' may have 'branches'")


# ---------------------------------------------------------------- glossary annotation

class Annotator:
    """Wrap glossary terms (whole word, case-sensitive, longest first) in tappable <abbr> tags."""

    def __init__(self, glossary: dict[str, dict]):
        self.g = glossary
        if glossary:
            alts = sorted(glossary, key=len, reverse=True)
            self.rx = re.compile(r"(?<![\w/\-])(" + "|".join(re.escape(a) for a in alts) + r")(?![\w/\-])")
        else:
            self.rx = None

    def __call__(self, text: str, used: set[str]) -> str:
        if not self.rx:
            return html.escape(text)
        out, pos = [], 0
        for m in self.rx.finditer(text):
            entry = self.g[m.group(1)]
            if entry["term"] in used:
                continue
            used.add(entry["term"])
            out.append(html.escape(text[pos:m.start()]))
            tip = entry["full"] if entry["full"] not in ("", "—", "-") else entry["term"]
            out.append(
                '<abbr class="g" tabindex="0" data-term="{t}" data-full="{f}" data-mean="{m}" data-ana="{a}">{w}</abbr>'.format(
                    t=html.escape(entry["term"]), f=html.escape(tip), m=html.escape(entry["meaning"]),
                    a=html.escape(entry["analogy"]), w=html.escape(m.group(1))))
            pos = m.end()
        out.append(html.escape(text[pos:]))
        return "".join(out)


# ---------------------------------------------------------------- rendering

def _step_html(s: dict, num: str, ann: Annotator, warns: dict) -> str:
    e = html.escape
    used: set[str] = set()
    typ, actor = s.get("type", "step"), s.get("actor", "you")
    eyebrow = TYPE_EYEBROW.get(typ)
    meta = [] if typ == "decision" else [f'<span class="chip">{e(ACTORS[actor])}</span>']
    if s.get("time"):
        meta.append(f'<span class="time" title="Typical time">{e(s["time"])}</span>')
    for w in s.get("warn", []):
        info = warns.get(w)
        tip = f' title="{e(info["mistake"])}"' if info else ""
        meta.append(f'<span class="wid"{tip}>{e(w)}</span>')
    head = (f'<summary><span class="eyebrow">{e(eyebrow)}</span>' if eyebrow else "<summary>")
    head += f'<span class="ttl">{ann(s["title"], used)}</span><span class="meta">{"".join(meta)}</span></summary>'
    body = []
    if s.get("detail"):
        body.append(f'<p class="detail">{ann(s["detail"], used)}</p>')
    if s.get("docs"):
        items = "".join(f"<li>{ann(d, used)}</li>" for d in s["docs"])
        body.append(f'<div class="docs"><span class="lbl">Documents</span><ul>{items}</ul></div>')
    for w in s.get("warn", []):
        info = warns.get(w)
        if info:
            body.append(f'<p class="wnote"><b>{e(w)}</b> {e(info["mistake"])}. <span>Fix: {e(info["fix"])}</span></p>')
    card = f'<details class="card" open>{head}' + (f'<div class="body">{"".join(body)}</div>' if body else "") + "</details>"
    rail = f'<div class="rail"><span class="num"><span>{e(num)}</span></span></div>'
    branches = ""
    if typ == "decision":
        cols = []
        for j, b in enumerate(s["branches"]):
            letter = "abc"[j]
            inner = "".join(_step_html(bs, f"{num}{letter}.{k}", ann, warns) for k, bs in enumerate(b["steps"], 1))
            if not inner:
                inner = '<li class="skip">Nothing extra. Carry on to the next step.</li>'
            cols.append(f'<div class="branch"><span class="blabel">{e(b["label"])}</span><ol class="flow sub">{inner}</ol></div>')
        branches = f'<div class="branches n{len(cols)}">{"".join(cols)}</div><div class="rejoin" aria-hidden="true">paths rejoin</div>'
    return (f'<li class="step t-{typ} a-{actor}" data-actor="{actor}">{rail}'
            f'<div class="stack">{card}{branches}</div></li>')


def _actors_used(steps: list, acc: list) -> list:
    for s in steps:
        if s.get("type") == "decision":
            for b in s.get("branches", []):
                _actors_used(b["steps"], acc)
            continue
        if s.get("actor", "you") not in acc:
            acc.append(s.get("actor", "you"))
        for b in s.get("branches", []):
            _actors_used(b["steps"], acc)
    return acc


def render(flow: dict, glossary: dict | None = None, warns: dict | None = None, standalone: bool = False) -> str:
    warns = warns or {}
    ann = Annotator(glossary or {})
    e = html.escape
    steps = "".join(_step_html(s, str(i), ann, warns) for i, s in enumerate(flow["steps"], 1))
    used_actors = [a for a in ACTORS if a in _actors_used(flow["steps"], [])]
    legend = "".join(
        f'<button type="button" class="lg a-{a}" data-actor="{a}" aria-pressed="false"><i></i>{e(ACTORS[a])}</button>'
        for a in used_actors)
    sub = flow.get("subtitle", "")
    search = (f"Step-by-step flow diagram for an Indian import/export task: {flow['title']}. "
              f"{sub} Coloured cards show who acts at each step, documents needed, decision forks and known traps.")
    page = PAGE.format(
        title=e(flow["title"]), search=e(search[:590]), subtitle=e(sub), steps=steps, legend=legend,
        count=sum(1 for _ in flow["steps"]), css=CSS, js=JS,
        gnote=("Dotted words are trade terms: tap or hover for a plain meaning." if glossary else ""))
    if standalone:
        page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
                f"</head><body>{page}</body></html>")
    return page


CSS = r"""
/* Layout: one vertical docket of numbered cards on a rail; forks open into side-by-side lanes, then rejoin. */
:root{
  --bg:#f3f6f5; --surface:#ffffff; --ink:#15211f; --muted:#5b6b68; --line:#cfd9d6; --rail:#b7c6c2;
  --warn:#b45309; --warn-bg:#fff5e6; --done:#15803d; --done-bg:#ecf8ef; --gate:#1f2b29; --gate-bg:#e6ecea;
  --tip-bg:#15211f; --tip-fg:#f3f6f5;
  --a-you:#3b4cca; --a-bank:#0f7b6c; --a-customs:#c2410c; --a-govt:#7e3aaf;
  --a-cb:#0369a1; --a-buyer:#b4236b; --a-supplier:#5f6d0f; --a-carrier:#8a5a2b;
  --f-display:"IBM Plex Sans Condensed","Arial Narrow",system-ui,sans-serif;
  --f-body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --f-mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#0f1514; --surface:#18201f; --ink:#e4ecea; --muted:#9aaba7; --line:#2c3836; --rail:#3a4a47;
  --warn:#f5a524; --warn-bg:#2a1f0c; --done:#4ade80; --done-bg:#0f2417; --gate:#e4ecea; --gate-bg:#22302d;
  --tip-bg:#e4ecea; --tip-fg:#0f1514;
  --a-you:#8c9bff; --a-bank:#4fd1bc; --a-customs:#fb923c; --a-govt:#c49bea;
  --a-cb:#5eb8f0; --a-buyer:#f27ab4; --a-supplier:#c3d34f; --a-carrier:#d6a26e; color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#0f1514; --surface:#18201f; --ink:#e4ecea; --muted:#9aaba7; --line:#2c3836; --rail:#3a4a47;
  --warn:#f5a524; --warn-bg:#2a1f0c; --done:#4ade80; --done-bg:#0f2417; --gate:#e4ecea; --gate-bg:#22302d;
  --tip-bg:#e4ecea; --tip-fg:#0f1514;
  --a-you:#8c9bff; --a-bank:#4fd1bc; --a-customs:#fb923c; --a-govt:#c49bea;
  --a-cb:#5eb8f0; --a-buyer:#f27ab4; --a-supplier:#c3d34f; --a-carrier:#d6a26e; color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:15px/1.5 var(--f-body);margin:0}
.wrap{max-width:52rem;margin:0 auto;padding-block:1.5rem 3rem;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
header h1{font:600 clamp(1.6rem,4vw,2.2rem)/1.15 var(--f-display);margin:0;text-wrap:balance;letter-spacing:-.01em}
header .sub{color:var(--muted);margin:.35rem 0 0}
header .kicker{font:500 .72rem/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:0 0 .6rem}
.legend{display:flex;flex-wrap:wrap;gap:.4rem;margin:1.1rem 0 .4rem}
.lg{font:500 .8rem/1 var(--f-body);color:var(--ink);background:var(--surface);border:1px solid var(--line);
  border-radius:999px;padding:.4rem .7rem;display:inline-flex;align-items:center;gap:.4rem;cursor:pointer}
.lg i{width:.7rem;height:.7rem;border-radius:50%;background:var(--ac)}
.lg[aria-pressed="true"]{border-color:var(--ac);box-shadow:inset 0 0 0 1px var(--ac)}
.tools{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center;color:var(--muted);font-size:.8rem;margin-bottom:1.2rem}
.tools button{font:inherit;color:var(--ink);background:none;border:0;text-decoration:underline;cursor:pointer;padding:0}
.keys{display:flex;flex-wrap:wrap;gap:.3rem .9rem}
.keys span::before{content:"";display:inline-block;width:.65rem;height:.65rem;margin-right:.3rem;vertical-align:-1px;border:2px solid var(--muted)}
.keys .k-gate::before{background:var(--gate);border-color:var(--gate)}
.keys .k-dec::before{transform:rotate(45deg) scale(.8)}
.keys .k-warn::before{border-color:var(--warn);background:var(--warn-bg)}
.keys .k-done::before{border-color:var(--done);background:var(--done);border-radius:50%}
.a-you{--ac:var(--a-you)}.a-bank{--ac:var(--a-bank)}.a-customs{--ac:var(--a-customs)}.a-govt{--ac:var(--a-govt)}
.a-cb{--ac:var(--a-cb)}.a-buyer{--ac:var(--a-buyer)}.a-supplier{--ac:var(--a-supplier)}.a-carrier{--ac:var(--a-carrier)}
ol.flow{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}
.step{display:grid;grid-template-columns:2.6rem minmax(0,1fr);gap:.7rem;position:relative;padding-bottom:1rem;transition:opacity .2s}
.step::before{content:"";position:absolute;left:1.3rem;top:2.4rem;bottom:0;width:2px;background:var(--rail);transform:translateX(-1px)}
.step:last-child::before{display:none}
.rail{display:flex;justify-content:center}
.num{width:2.4rem;height:2.4rem;border-radius:50%;display:grid;place-items:center;background:var(--ac);color:var(--surface);
  font:600 .8rem/1 var(--f-mono);font-variant-numeric:tabular-nums;position:relative;z-index:1}
.sub .num{width:2rem;height:2rem;font-size:.66rem}
.t-decision>.rail .num{border-radius:.35rem;transform:rotate(45deg);background:var(--surface);color:var(--ink);border:2px solid var(--ink)}
.t-decision>.rail .num{font-size:.75rem}
.t-decision>.rail .num>span{transform:rotate(-45deg)}
.t-done>.rail .num{background:var(--done)}
.t-warning>.rail .num{background:var(--warn)}
.t-gate>.rail .num{background:var(--gate);color:var(--bg);border-radius:.3rem}
.stack{min-width:0;display:flex;flex-direction:column;gap:.6rem}
.card{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--ac);border-radius:.4rem}
.card summary{list-style:none;cursor:pointer;padding:.65rem .85rem;display:flex;flex-direction:column;gap:.35rem}
.card summary::-webkit-details-marker{display:none}
.card summary:focus-visible,.lg:focus-visible,.g:focus-visible,.tools button:focus-visible{outline:2px solid var(--ac,var(--ink));outline-offset:2px}
.ttl{font:600 1.02rem/1.3 var(--f-body);text-wrap:balance}
.eyebrow{font:600 .68rem/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.meta{display:flex;flex-wrap:wrap;gap:.35rem;align-items:center}
.chip{font:600 .72rem/1 var(--f-body);color:var(--ac);border:1px solid var(--ac);border-radius:999px;padding:.22rem .5rem}
.time{font:500 .74rem/1 var(--f-mono);color:var(--muted)}
.time::before{content:"⏱ "}
.wid{font:600 .72rem/1 var(--f-mono);color:var(--warn);background:var(--warn-bg);border:1px solid var(--warn);border-radius:.25rem;padding:.2rem .4rem}
.body{padding:0 .85rem .8rem;display:flex;flex-direction:column;gap:.55rem;border-top:1px dashed var(--line);padding-top:.6rem}
.detail{margin:0;max-width:65ch}
.docs .lbl{font:600 .68rem/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.docs ul{margin:.35rem 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:.3rem}
.docs li{font-size:.82rem;background:var(--bg);border:1px solid var(--line);border-radius:.25rem;padding:.15rem .45rem}
.docs li::before{content:"▤ ";color:var(--muted)}
.wnote{margin:0;font-size:.85rem;background:var(--warn-bg);border-radius:.3rem;padding:.45rem .6rem}
.wnote b{color:var(--warn);font-family:var(--f-mono)}
.wnote span{color:var(--muted)}
.t-gate>.stack>.card{background:var(--gate-bg);border-left-color:var(--gate);border-style:solid;border-left-width:6px}
.t-warning>.stack>.card{background:var(--warn-bg);border-color:var(--warn)}
.t-warning>.stack>.card .eyebrow{color:var(--warn)}
.t-done>.stack>.card{background:var(--done-bg);border-color:var(--done)}
.t-done>.stack>.card .eyebrow{color:var(--done)}
.t-decision>.stack>.card{border-left-color:var(--ink);border-style:dashed;border-left-style:solid}
.branches{display:grid;gap:.7rem;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr))}
.branch{min-width:0;border:1px dashed var(--rail);border-radius:.5rem;padding:.7rem .6rem .2rem;position:relative}
.blabel{display:inline-block;font:600 .75rem/1 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;
  background:var(--ink);color:var(--bg);border-radius:.25rem;padding:.3rem .5rem;margin-bottom:.6rem}
.skip{color:var(--muted);font-size:.85rem;padding:.2rem 0 .8rem}
.rejoin{font:500 .68rem/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);text-align:center}
.rejoin::before{content:"↓ "}
abbr.g{text-decoration:underline dotted;text-underline-offset:3px;cursor:help;border:0}
#tip{position:fixed;z-index:20;max-width:min(20rem,calc(100vw - 32px));background:var(--tip-bg);color:var(--tip-fg);
  border-radius:.4rem;padding:.6rem .75rem;font-size:.85rem;line-height:1.4;box-shadow:0 6px 24px rgba(0,0,0,.25)}
#tip b{display:block;font-family:var(--f-mono);font-size:.78rem;margin-bottom:.15rem}
#tip i{display:block;margin-top:.35rem;opacity:.85}
body[data-focus] .step{opacity:.28}
body[data-focus="you"] .step[data-actor="you"],body[data-focus="bank"] .step[data-actor="bank"],
body[data-focus="customs"] .step[data-actor="customs"],body[data-focus="govt"] .step[data-actor="govt"],
body[data-focus="cb"] .step[data-actor="cb"],body[data-focus="buyer"] .step[data-actor="buyer"],
body[data-focus="supplier"] .step[data-actor="supplier"],body[data-focus="carrier"] .step[data-actor="carrier"]{opacity:1}
body[data-focus] .t-decision{opacity:1}
footer{color:var(--muted);font-size:.78rem;margin-top:1.5rem;border-top:1px solid var(--line);padding-top:.8rem;max-width:65ch}
@media (max-width:30rem){.step{grid-template-columns:2rem minmax(0,1fr);gap:.5rem}.step::before{left:1rem}
  .num{width:2rem;height:2rem;font-size:.7rem}.branches{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.step{transition:none}}
@media print{.legend,.tools{display:none}body{background:#fff}.card{break-inside:avoid}}
"""

JS = r"""
(function(){
  var tip=document.getElementById('tip'), cur=null;
  function show(el){
    cur=el; tip.textContent='';
    var b=document.createElement('b'); b.textContent=el.dataset.term+' · '+el.dataset.full;
    var m=document.createElement('span'); m.textContent=el.dataset.mean;
    tip.appendChild(b); tip.appendChild(m);
    if(el.dataset.ana){var a=document.createElement('i'); a.textContent='Think of it as: '+el.dataset.ana; tip.appendChild(a);}
    tip.hidden=false;
    var r=el.getBoundingClientRect(), w=tip.offsetWidth, h=tip.offsetHeight;
    var x=Math.min(Math.max(16,r.left), window.innerWidth-w-16);
    var y=r.bottom+8; if(y+h>window.innerHeight-8) y=Math.max(8,r.top-h-8);
    tip.style.left=x+'px'; tip.style.top=y+'px';
  }
  function hide(){tip.hidden=true; cur=null;}
  document.addEventListener('mouseover',function(e){var g=e.target.closest&&e.target.closest('abbr.g'); if(g) show(g);});
  document.addEventListener('mouseout',function(e){var g=e.target.closest&&e.target.closest('abbr.g'); if(g) hide();});
  document.addEventListener('focusin',function(e){if(e.target.matches&&e.target.matches('abbr.g')) show(e.target);});
  document.addEventListener('focusout',function(e){if(e.target.matches&&e.target.matches('abbr.g')) hide();});
  document.addEventListener('click',function(e){
    var g=e.target.closest&&e.target.closest('abbr.g');
    if(g){e.preventDefault(); if(cur===g) hide(); else show(g); return;}
    if(!tip.hidden) hide();
  },true);
  window.addEventListener('scroll',function(){if(!tip.hidden) hide();},{passive:true});
  document.addEventListener('keydown',function(e){if(e.key==='Escape') hide();});
  var btns=document.querySelectorAll('.lg');
  btns.forEach(function(btn){btn.addEventListener('click',function(){
    var on=btn.getAttribute('aria-pressed')!=='true';
    btns.forEach(function(x){x.setAttribute('aria-pressed','false');});
    if(on){btn.setAttribute('aria-pressed','true'); document.body.dataset.focus=btn.dataset.actor;}
    else delete document.body.dataset.focus;
  });});
  function setAll(open){document.querySelectorAll('details.card').forEach(function(d){d.open=open;});}
  document.getElementById('expand').addEventListener('click',function(){setAll(true);});
  document.getElementById('collapse').addEventListener('click',function(){setAll(false);});
})();
"""

PAGE = """<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans+Condensed:wght@600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>{css}</style>
<div class="wrap">
<header>
<p class="kicker">India EXIM · step map · {count} steps</p>
<h1>{title}</h1>
<p class="sub">{subtitle}</p>
</header>
<nav class="legend" aria-label="Who acts. Tap one to focus its steps">{legend}</nav>
<div class="tools"><span class="keys"><span class="k-gate">Gate</span><span class="k-dec">Decision</span><span class="k-warn">Trap (W-ID)</span><span class="k-done">Finish</span></span>
<span><button type="button" id="expand">Expand all</button> · <button type="button" id="collapse">Collapse all</button></span></div>
<ol class="flow">{steps}</ol>
<footer>{gnote} W-IDs refer to the traps list in the india-exim-intelligence skill (references/COMMON_MISTAKES.md). Times are typical, not guaranteed; officers and banks decide.</footer>
</div>
<div id="tip" role="tooltip" hidden></div>
<script>{js}</script>
"""


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Render a steps JSON as a coloured HTML flow.")
    ap.add_argument("flow", help="path to the flow JSON ('-' for stdin)")
    ap.add_argument("-o", "--out", help="output .html path (default: stdout)")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="skill root containing references/ (default: the script's parent folder)")
    ap.add_argument("--no-glossary", action="store_true", help="do not add glossary tooltips")
    ap.add_argument("--standalone", action="store_true", help="wrap in a full HTML document for local opening")
    a = ap.parse_args(argv)
    root = Path(a.root)
    try:
        raw = sys.stdin.read() if a.flow == "-" else Path(a.flow).read_text(encoding="utf-8")
        flow = json.loads(raw)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: cannot read flow JSON: {exc}", file=sys.stderr)
        return 2
    warns = load_warnings(root / "references" / "COMMON_MISTAKES.md")
    try:
        validate(flow, warns)
    except FlowError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    glossary = {} if a.no_glossary else load_glossary(root / "references" / "GLOSSARY.md")
    page = render(flow, glossary, warns, standalone=a.standalone)
    if a.out:
        Path(a.out).write_text(page, encoding="utf-8")
        print(f"wrote {a.out} ({len(page):,} bytes, {len(glossary)} glossary terms, {len(warns)} W-IDs known)")
    else:
        sys.stdout.write(page)
    return 0


if __name__ == "__main__":
    sys.exit(main())
