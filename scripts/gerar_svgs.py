"""Gera os SVGs animados do perfil (cabeçalho, seções e rodapé), versões clara e escura."""
import sys, os

OUT = sys.argv[1]
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#f0f6fc", muted="#8b949e",
                 a1="#58a6ff", a2="#a371f7", ok="#3fb950", warn="#d29922", dots="#21262d"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  a1="#0969da", a2="#8250df", ok="#1a7f37", warn="#9a6700", dots="#eaeef2"),
}

PHRASES = ["Construindo aplicações com IA generativa",
           "RAG que cita a fonte e recusa o que não sabe",
           "Agentes de IA com limites e plano B",
           "Medir antes de afirmar"]
CH = 18 * 0.602  # largura média de um caractere monoespaçado de 18px


def header(t):
    T, slot = 16, 4  # ciclo total e tempo de cada frase (s)
    x0, y0 = 104, 236
    clips, texts = [], []
    for i, p in enumerate(PHRASES):
        w = round(len(p) * CH)
        kt = "0;0.10;0.21;0.25;1"
        vals = f"0;{w};{w};0;0"
        clips.append(f'<clipPath id="c{i}"><rect x="{x0}" y="{y0-20}" width="0" height="28">'
                     f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{T}s" begin="{i*slot}s" repeatCount="indefinite"/></rect></clipPath>')
        texts.append(f'<text class="type" x="{x0}" y="{y0}" clip-path="url(#c{i})">{p}</text>')
        texts.append(f'<rect class="cur" x="{x0}" y="{y0-16}" width="10" height="20" opacity="0">'
                     f'<animate attributeName="x" values="{x0};{x0+w+2};{x0+w+2};{x0};{x0}" keyTimes="{kt}" dur="{T}s" begin="{i*slot}s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.249;0.25;1" calcMode="discrete" dur="{T}s" begin="{i*slot}s" repeatCount="indefinite"/></rect>')

    chips = [  # x, y, w, rótulo
        (800, 60, 120, "pergunta"), (980, 60, 120, "documentos"),
        (980, 150, 120, "LLM"), (770, 150, 160, "resposta + fonte"), (875, 228, 140, "avaliação")]
    chip_svg = "".join(
        f'<g class="chip" style="animation-delay:{0.5+i*0.15:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="34" rx="17"/>'
        f'<text x="{x+w/2}" y="{y+22}" text-anchor="middle">{lab}</text></g>' for i, (x, y, w, lab) in enumerate(chips))
    edges = ["M920,77 H980", "M1040,94 V150", "M980,167 H930", "M850,184 V245 H875", "M1040,184 V245 H1015"]
    edge_svg = "".join(f'<path class="flow" d="{d}"/>' for d in edges)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="Thomaz Leal, AI Engineer · LLMs · RAG · Agentes de IA">
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t['dots']}"/></pattern>
  {''.join(clips)}
</defs>
<style>
  .name {{ font: 700 58px {FONT}; fill: {t['text']}; letter-spacing: -1.5px; animation: up .9s ease-out both; }}
  .role {{ font: 500 22px {FONT}; fill: {t['muted']}; animation: up .9s .2s ease-out both; }}
  .role tspan.hl {{ fill: url(#g); font-weight: 700; }}
  .prompt {{ font: 700 18px {MONO}; fill: {t['a1']}; }}
  .type {{ font: 500 18px {MONO}; fill: {t['text']}; }}
  .cur {{ fill: {t['a1']}; }}
  .status {{ font: 500 14px {MONO}; fill: {t['muted']}; animation: up .9s .4s ease-out both; }}
  .chip rect {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .chip text {{ font: 600 14px {FONT}; fill: {t['text']}; }}
  .chip {{ animation: pop .6s ease-out both; transform-box: fill-box; transform-origin: center; }}
  .flow {{ fill: none; stroke: {t['a1']}; stroke-width: 1.6; stroke-dasharray: 5 7; opacity: .7; animation: dash 1s linear infinite; }}
  .pulse {{ animation: pulse 2s ease-in-out infinite; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes pop {{ from {{ opacity: 0; transform: scale(.85); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
  @keyframes pulse {{ 50% {{ opacity: .25; }} }}
</style>
<rect width="1200" height="300" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<rect x="1" y="1" width="1198" height="298" rx="16" fill="url(#dots)"/>
<rect x="0" y="0" width="1200" height="4" rx="2" fill="url(#g)"/>

<text class="name" x="80" y="118">Thomaz Leal</text>
<text class="role" x="82" y="160"><tspan class="hl">AI Engineer</tspan> · LLMs · RAG · Agentes de IA</text>

<text class="prompt" x="80" y="236">&gt;</text>
{''.join(texts)}

<circle class="pulse" cx="86" cy="270" r="5" fill="{t['ok']}"/>
<text class="status" x="100" y="275">Aberto a vagas de AI Engineer · Brasília, DF</text>

{edge_svg}
<circle r="5" fill="url(#g)"><animateMotion dur="4s" repeatCount="indefinite" path="M860,77 H1040 V167 H850 V245 H945"/></circle>
{chip_svg}
</svg>
'''


# ---------- moldura comum das seções ----------

def card(t, h, num, title, body, css="", sub=None):
    subtitle = f'<text class="sub" x="80" y="112">{esc(sub)}</text>' if sub else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="{esc(title)}">
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t['dots']}"/></pattern>
</defs>
<style>
  .num {{ font: 700 14px {MONO}; fill: url(#g); letter-spacing: 1px; }}
  .title {{ font: 700 28px {FONT}; fill: {t['text']}; letter-spacing: -.5px; }}
  .sub {{ font: 400 16px {FONT}; fill: {t['muted']}; }}
  .in {{ animation: up .8s ease-out both; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes pop {{ from {{ opacity: 0; transform: scale(.9); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes dash {{ to {{ stroke-dashoffset: -22; }} }}
  @keyframes pulse {{ 50% {{ opacity: .3; }} }}
  {css}
</style>
<rect width="1200" height="{h}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<rect x="1" y="1" width="1198" height="{h-2}" rx="16" fill="url(#dots)"/>
<rect x="0" y="0" width="1200" height="4" rx="2" fill="url(#g)"/>
<text class="num" x="80" y="48">{num} //</text>
<text class="title" x="80" y="84">{esc(title)}</text>
{subtitle}
{body}
</svg>
'''


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def rich(line):
    """'texto **negrito** texto' -> tspans."""
    out = []
    for i, part in enumerate(line.split("**")):
        if part:
            out.append(f'<tspan class="b">{esc(part)}</tspan>' if i % 2 else esc(part))
    return "".join(out)


def wrap(text, maxc):
    """Quebra em linhas por número de caracteres visíveis, mantendo os ** de negrito fechados por linha."""
    lines, cur = [], ""
    for w in text.split():
        cand = f"{cur} {w}".strip()
        if len(cand.replace("**", "")) > maxc and cur:
            lines.append(cur)
            cur = w
        else:
            cur = cand
    lines.append(cur)
    out, carry = [], False
    for l in lines:
        if carry:
            l = "**" + l
        carry = l.count("**") % 2 == 1
        out.append(l + "**" if carry else l)
    return out


SOBRE = [
    "Sou **Thomaz Leal**, profissional de tecnologia em Brasília, em transição para **AI Engineer**.",
    "Tenho **3 anos de experiência em tecnologia**, com suporte a sistemas, treinamento de usuários, "
    "consultas SQL e dashboards em Power BI.",
    "No suporte, vi de perto o que acontece quando um sistema falha na mão de quem usa. É essa experiência "
    "que levo para a IA: **testar, medir e ter plano B**, e não só fazer a demo funcionar.",
    "Uso IA para desenvolver, mas leio e reviso tudo o que ela gera. Aqui publico o que construo.",
]

FICHA = [
    ("função", ["AI Engineer"]),
    ("experiência", ["3 anos em tecnologia"]),
    ("formação", ["Análise e Desenvolvimento de Sistemas", "UniCEUB"]),
    ("pós-graduação (em andamento)", ["Data Science", "Desenvolvimento Full Stack", "Engenharia de Software"]),
    ("base", ["Suporte · SQL · Power BI"]),
    ("local", ["Brasília, DF · aberto a remoto"]),
]


def quem_sou(t):
    parts, y, k = [], 138, 0
    for i, par in enumerate(SOBRE):
        cls = "lead" if i == 0 else "p"
        for l in wrap(par, 58 if i == 0 else 72):
            parts.append(f'<text class="{cls} in" x="104" y="{y}" style="animation-delay:{.1+k*.08:.2f}s">{rich(l)}</text>')
            y += 34 if i == 0 else 28
            k += 1
        y += 14
    parts.insert(0, f'<rect x="80" y="116" width="4" height="{y-14-122}" rx="2" fill="url(#g)"/>')
    # trajetória: suporte -> dados -> IA
    parts.append(f'<text class="fl in" x="104" y="{y+8}" style="animation-delay:.6s">trajetória</text>')
    cx, cyy = 104, y + 22
    for n, lab in enumerate(["Suporte e treinamento", "Dados e SQL", "IA aplicada"]):
        w = round(len(lab) * 8 + 32)
        cls = "tj last" if n == 2 else "tj"
        parts.append(f'<g class="{cls} in" style="animation-delay:{.7+n*.15:.2f}s"><rect x="{cx}" y="{cyy}" width="{w}" height="32" rx="16"/>'
                     f'<text x="{cx+w/2}" y="{cyy+21}" text-anchor="middle">{lab}</text></g>')
        if n < 2:
            parts.append(f'<path class="tjf" d="M{cx+w+6},{cyy+16} H{cx+w+38}"/><path class="tja" d="M{cx+w+32},{cyy+11} L{cx+w+38},{cyy+16} L{cx+w+32},{cyy+21}"/>')
        cx += w + 44
    y = cyy + 32 + 14
    left_end = y - 14


    fx, fy, fw = 760, 112, 360
    rows, ry = [], fy + 40
    for j, (lab, vals) in enumerate(FICHA):
        rows.append(f'<g class="fr" style="animation-delay:{.3+j*.1:.2f}s">'
                    f'<text class="fl" x="{fx+24}" y="{ry}">{esc(lab)}</text>'
                    + "".join(f'<text class="fv" x="{fx+24}" y="{ry+22+n*20}">{esc(v)}</text>' for n, v in enumerate(vals))
                    + "</g>")
        ry += 22 + len(vals) * 20 + 16
    fh = ry - fy - 4
    ficha = (f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="14" class="fc"/>'
             f'<circle cx="{fx+fw-28}" cy="{fy+26}" r="5" class="live"/>' + "".join(rows))
    h = max(left_end, fy + fh) + 40
    css = f'''.lead {{ font: 500 21px {FONT}; fill: {t['text']}; letter-spacing: -.2px; }}
  .p {{ font: 400 16.5px {FONT}; fill: {t['muted']}; }}
  .b {{ font-weight: 700; fill: {t['text']}; }}
  .lead .b {{ fill: url(#g); }}
  .fc {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .fl {{ font: 600 11.5px {MONO}; fill: {t['muted']}; text-transform: uppercase; letter-spacing: .6px; }}
  .fv {{ font: 600 15px {FONT}; fill: {t['text']}; }}
  .fr {{ animation: slide .6s ease-out both; }}
  .live {{ fill: {t['ok']}; animation: pulse 2s ease-in-out infinite; }}
  .tj rect {{ fill: {t['panel']}; stroke: {t['border']}; }} .tj text {{ font: 600 13.5px {FONT}; fill: {t['muted']}; }}
  .tj.last rect {{ stroke: url(#g); stroke-width: 1.6; }} .tj.last text {{ fill: {t['text']}; }}
  .tjf {{ fill: none; stroke: {t['muted']}; stroke-width: 1.4; stroke-dasharray: 4 4; animation: dash 1s linear infinite; }}
  .tja {{ fill: none; stroke: {t['muted']}; stroke-width: 1.4; }}
  @keyframes slide {{ from {{ opacity: 0; transform: translateX(14px); }} to {{ opacity: 1; transform: none; }} }}'''
    return card(t, h, "01", "Quem sou", "".join(parts) + ficha, css)


# ---------- 02 projetos: prévias animadas ----------

class Seq:
    """Gera keyframes de aparecer/sumir em pontos do ciclo (em %)."""
    def __init__(self, T):
        self.T, self.css, self.n = T, [], 0

    def at(self, start, end=93):
        self.n += 1
        k = f"s{self.n}"
        self.css.append(f"@keyframes {k} {{ 0%, {start}% {{ opacity: 0; transform: translateY(6px); }} "
                        f"{start+3}%, {end}% {{ opacity: 1; transform: none; }} {min(end+4, 100)}%, 100% {{ opacity: 0; }} }}")
        return f'style="animation: {k} {self.T}s ease-out infinite"'


def pill(x, y, label, cls):
    w = round(len(label) * 7.6 + 24)
    return w, f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="24" rx="12"/><text x="{x+w/2}" y="{y+16}" text-anchor="middle">{esc(label)}</text></g>'


def chat_bubble(x, y, text, who, attrs):
    w = round(len(text) * 7.3 + 28)
    if who == "user":
        x -= w
    return w, f'<g {attrs}><rect x="{x}" y="{y}" width="{w}" height="28" rx="14" class="b-{who}"/><text x="{x+14}" y="{y+19}" class="bt">{esc(text)}</text></g>'


def prev_curriculo(sx, sy, sw, sh, q):
    right = sx + 560
    out = []
    _, u1 = chat_bubble(right, sy + 16, "Onde você se formou?", "user", q.at(4))
    out.append(u1)
    out.append(f'<g {q.at(10, 17)}>' + "".join(f'<circle cx="{sx+30+i*12}" cy="{sy+66}" r="3.5" class="typing" style="animation-delay:{i*.15:.2f}s"/>' for i in range(3)) + "</g>")
    w, b1 = chat_bubble(sx + 16, sy + 52, "Análise e Desenvolvimento de Sistemas, UniCEUB.", "bot", q.at(19))
    out.append(b1)
    out.append(f'<g {q.at(23)}>' + pill(sx + 26 + w, sy + 54, "fonte: formacao.md", "src")[1] + "</g>")
    _, u2 = chat_bubble(right, sy + 92, "Quantos anos de experiência com Java?", "user", q.at(42))
    out.append(u2)
    out.append(f'<g {q.at(48, 55)}>' + "".join(f'<circle cx="{sx+30+i*12}" cy="{sy+142}" r="3.5" class="typing" style="animation-delay:{i*.15:.2f}s"/>' for i in range(3)) + "</g>")
    w, b2 = chat_bubble(sx + 16, sy + 128, "Não tenho essa informação.", "bot", q.at(57))
    out.append(b2)
    out.append(f'<g {q.at(61)}>' + pill(sx + 26 + w, sy + 130, "recusa: sem fonte", "ref")[1] + "</g>")

    # mini fluxo à direita
    cy = sy + 84
    fx = sx + 610
    nodes = [(fx, cy - 14, 90, "pergunta", "fn"), (fx + 115, cy - 14, 80, "busca", "fn"),
             (fx + 225, sy + 26, 140, "resposta + fonte", "fn ok"), (fx + 225, sy + 114, 140, "não sei", "fn wr")]
    edges = [f"M{fx+90},{cy} H{fx+115}", f"M{fx+195},{cy} H{fx+210} V{sy+40} H{fx+225}", f"M{fx+210},{cy} V{sy+128} H{fx+225}"]
    out += [f'<path class="flow" d="{d}"/>' for d in edges]
    out.append(f'<circle r="5" class="dok"><animateMotion dur="5s" repeatCount="indefinite" path="M{fx+45},{cy} H{fx+210} V{sy+40} H{fx+295}"/></circle>')
    out.append(f'<circle r="5" class="dwr"><animateMotion dur="5s" begin="-2.5s" repeatCount="indefinite" path="M{fx+45},{cy} H{fx+210} V{sy+128} H{fx+295}"/></circle>')
    out += [f'<g class="{c}"><rect x="{x}" y="{y}" width="{w}" height="28" rx="14"/><text x="{x+w/2}" y="{y+19}" text-anchor="middle">{esc(l)}</text></g>' for x, y, w, l, c in nodes]
    out.append(f'<line x1="{sx+585}" y1="{sy+16}" x2="{sx+585}" y2="{sy+sh-16}" class="sep"/>')
    return "".join(out)


def prev_rag(sx, sy, sw, sh, q):
    out = [f'<text class="mh" x="{sx+16}" y="{sy+22}">caso</text>',
           f'<text class="mh" x="{sx+250}" y="{sy+22}">resposta</text>',
           f'<text class="mh" x="{sx+350}" y="{sy+22}">fonte</text>']
    rows = [("pergunta 01", "✓", "✓", "ok"), ("pergunta 02", "✓", "✓", "ok"), ("armadilha 01", "recusou", "—", "wr")]
    for i, (c, r, f, cls) in enumerate(rows):
        y = sy + 46 + i * 22
        out.append(f'<text class="mc" x="{sx+16}" y="{y}">{c}</text>')
        out.append(f'<g {q.at(10+i*18)}><text class="m {cls}" x="{sx+250}" y="{y}">{r}</text><text class="m {cls}" x="{sx+350}" y="{y}">{f}</text></g>')
    out.append(f'<rect x="{sx+8}" y="{sy+31}" width="{sw-16}" height="21" rx="4" class="scan"><animate attributeName="y" values="{sy+31};{sy+53};{sy+75};{sy+31}" keyTimes="0;.33;.66;1" calcMode="discrete" dur="6s" repeatCount="indefinite"/></rect>')
    out.append(f'<text class="mf" x="{sx+16}" y="{sy+sh-12}">acerto —  ·  citação —  ·  medidos na publicação</text>')
    return "".join(out)


def prev_triagem(sx, sy, sw, sh, q):
    out = []
    rows = [("Não consigo acessar o sistema", "acesso", "tag"), ("Relatório saiu com erro", "relatório", "tag"),
            ("Pedido fora do que sei resolver", "→ pessoa", "tag wr")]
    for i, (txt, tag, cls) in enumerate(rows):
        y = sy + 14 + i * 34
        out.append(f'<g {q.at(4+i*22)}><rect x="{sx+16}" y="{y}" width="250" height="26" rx="6" class="tk"/>'
                   f'<text class="bt" x="{sx+28}" y="{y+18}">{esc(txt)}</text></g>')
        out.append(f'<path class="flow" d="M{sx+272},{y+13} H{sx+330}" {q.at(8+i*22)}/>')
        out.append(f'<g {q.at(12+i*22)}>' + pill(sx + 338, y + 1, tag, cls)[1] + "</g>")
    return "".join(out)


def prev_extracao(sx, sy, sw, sh, q):
    out = [f'<rect x="{sx+16}" y="{sy+12}" width="110" height="{sh-24}" rx="6" class="doc"/>']
    out += [f'<rect x="{sx+28}" y="{sy+26+i*14}" width="{[80, 60, 70, 50, 74, 40][i]}" height="5" rx="2" class="dl"/>' for i in range(6)]
    out.append(f'<rect x="{sx+18}" y="{sy+14}" width="106" height="3" class="scanl"><animate attributeName="y" values="{sy+14};{sy+sh-17};{sy+14}" dur="3s" repeatCount="indefinite"/></rect>')
    out.append(f'<path class="flow" d="M{sx+136},{sy+sh/2} H{sx+176}"/>')
    lines = ["{", '  "emissor": "…",', '  "valor": "…",', '  "vencimento": "…",', '  "válido": true', "}"]
    for i, l in enumerate(lines):
        out.append(f'<text class="js" x="{sx+190}" y="{sy+24+i*16}" {q.at(4+i*9)}>{esc(l)}</text>')
    return "".join(out)


def prev_hl7(sx, sy, sw, sh, q):
    out = []
    segs = [("MSH", r"|^~\&|LAB|HOSP|…", "cabeçalho"), ("PID", "|1||…||TESTE^PACIENTE", "paciente"),
            ("OBX", "|1|NM|GLU^Glicose||…|mg/dL", "resultado")]
    for i, (seg, rest, lab) in enumerate(segs):
        y = sy + 30 + i * 30
        out.append(f'<text class="js" x="{sx+16}" y="{y}"><tspan class="seg">{seg}</tspan>{esc(rest)}</text>')
        out.append(f'<g {q.at(8+i*25, 30+i*25)}>' + pill(sx + 320, y - 17, f"{seg} = {lab}", "src")[1] + "</g>")
    out.append(f'<rect x="{sx+10}" y="{sy+12}" width="40" height="24" rx="4" class="scan"><animate attributeName="y" values="{sy+12};{sy+42};{sy+72};{sy+12}" keyTimes="0;.33;.66;1" calcMode="discrete" dur="9s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def projetos(t):
    q = Seq(12)
    big = (80, 140, 1040, 300)
    small = [(80, 460), (610, 460), (80, 730), (610, 730)]
    items = [
        ("01", "Currículo conversacional", "Responde sobre a minha carreira só com fatos verificados, cita a fonte e recusa o que não sabe",
         "próximo", "RAG · citação · recusa · avaliação", prev_curriculo),
        ("02", "RAG com citação e avaliação", "Busca em texto público, cita a fonte e mede a taxa de acerto",
         "planejado", "embeddings · busca · avaliação", prev_rag),
        ("03", "Agente de triagem de chamados", "Classifica chamados e passa para uma pessoa quando não sabe",
         "planejado", "agentes · ferramentas · plano B", prev_triagem),
        ("04", "Extração de dados de documentos", "Extrai campos em formato estruturado, valida e mede o acerto",
         "planejado", "saída estruturada · validação", prev_extracao),
        ("05", "Assistente HL7 / FHIR", "Lê e valida mensagens sintéticas de saúde",
         "planejado", "HL7 v2 · FHIR · sintético", prev_hl7),
    ]
    parts = []
    for i, (num, name, desc, status, tags, fn) in enumerate(items):
        x, y, w, h = big if i == 0 else (*small[i - 1], 510, 250)
        sx, sy, sw, sh = x + 24, y + 76, w - 48, h - 76 - 52
        w2, st = pill(0, 0, status, "next" if status == "próximo" else "plan")
        w1, pv = pill(0, 0, "prévia", "pv")
        px = x + w - 24 - w2
        parts.append(f'''<g class="in" style="animation-delay:{.1+i*.12:.2f}s">
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" class="pc"/>
<text class="pn" x="{x+24}" y="{y+34}"><tspan class="pnum">{num}</tspan>  {esc(name)}</text>
<text class="pd" x="{x+24}" y="{y+58}">{esc(desc)}</text>
<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10" class="scr"/>
{fn(sx, sy, sw, sh, q)}
<text class="tg" x="{x+24}" y="{y+h-20}">{esc(tags)}</text>
<g transform="translate({px - w1 - 8},{y+h-36})">{pv}</g><g transform="translate({px},{y+h-36})">{st}</g>
</g>''')
    css = f'''.pc {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .scr {{ fill: {t['bg']}; stroke: {t['border']}; }}
  .pn {{ font: 700 17px {FONT}; fill: {t['text']}; }}
  .pnum {{ font: 700 14px {MONO}; fill: url(#g); }}
  .pd {{ font: 400 14px {FONT}; fill: {t['muted']}; }}
  .tg {{ font: 500 12.5px {MONO}; fill: {t['muted']}; }}
  .pv rect {{ fill: none; stroke: {t['border']}; stroke-dasharray: 3 3; }} .pv text {{ font: 600 12px {MONO}; fill: {t['muted']}; }}
  .next rect {{ fill: none; stroke: {t['ok']}; }} .next text {{ font: 600 12px {MONO}; fill: {t['ok']}; }}
  .plan rect {{ fill: none; stroke: {t['border']}; }} .plan text {{ font: 600 12px {MONO}; fill: {t['muted']}; }}
  .src rect {{ fill: none; stroke: {t['a1']}; }} .src text {{ font: 600 11.5px {MONO}; fill: {t['a1']}; }}
  .ref rect {{ fill: none; stroke: {t['warn']}; }} .ref text {{ font: 600 11.5px {MONO}; fill: {t['warn']}; }}
  .tag rect {{ fill: none; stroke: {t['a2']}; }} .tag text {{ font: 600 11.5px {MONO}; fill: {t['a2']}; }}
  .tag.wr rect {{ stroke: {t['warn']}; }} .tag.wr text {{ fill: {t['warn']}; }}
  .b-user {{ fill: {t['a1']}; opacity: .18; }} .b-bot {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .bt {{ font: 500 13px {FONT}; fill: {t['text']}; }}
  .typing {{ fill: {t['muted']}; animation: pulse 1s ease-in-out infinite; }}
  .fn rect {{ fill: {t['panel']}; stroke: {t['border']}; }} .fn text {{ font: 600 12.5px {FONT}; fill: {t['text']}; }}
  .fn.ok rect {{ stroke: {t['ok']}; }} .fn.wr rect {{ stroke: {t['warn']}; }}
  .dok {{ fill: {t['ok']}; }} .dwr {{ fill: {t['warn']}; }}
  .flow {{ fill: none; stroke: {t['muted']}; stroke-width: 1.3; stroke-dasharray: 4 5; animation: dash 1s linear infinite; }}
  .sep {{ stroke: {t['border']}; }}
  .mh {{ font: 600 11px {MONO}; fill: {t['muted']}; text-transform: uppercase; }}
  .mc {{ font: 500 12.5px {MONO}; fill: {t['text']}; }}
  .m {{ font: 700 12.5px {MONO}; }} .m.ok {{ fill: {t['ok']}; }} .m.wr {{ fill: {t['warn']}; }}
  .mf {{ font: 500 11.5px {MONO}; fill: {t['muted']}; }}
  .scan {{ fill: {t['a1']}; opacity: .10; }}
  .tk {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .doc {{ fill: {t['panel']}; stroke: {t['border']}; }} .dl {{ fill: {t['border']}; }}
  .scanl {{ fill: {t['a1']}; opacity: .5; }}
  .js {{ font: 500 12.5px {MONO}; fill: {t['text']}; white-space: pre; }}
  .seg {{ font-weight: 700; fill: {t['a2']}; }}
  ''' + "\n  ".join(q.css)
    return card(t, 1020, "02", "Projetos", "".join(parts), css,
                sub="Um projeto público por vez, cada um com código, avaliação e limites conhecidos. As telas são prévias.")


# ---------- 03 trilha ----------

def trilha(t):
    stages = [("Fundamentos", "SQL · APIs REST", "LLMs e prompts"), ("RAG", "busca · fonte", "recusa"),
              ("Agentes", "ferramentas", "plano B"), ("Avaliação", "testes · métricas", "erros conhecidos"),
              ("Produção", "deploy · custo", "monitoramento")]
    xs = [170 + i * 215 for i in range(5)]
    y = 186
    parts = [f'<defs><linearGradient id="gl" gradientUnits="userSpaceOnUse" x1="{xs[0]}" x2="{xs[1]}" y1="0" y2="0"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient></defs>',
             f'<line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" class="rail"/>',
             f'<line x1="{xs[0]}" y1="{y}" x2="{xs[1]}" y2="{y}" class="prog"/>']
    for i, (name, l1, l2) in enumerate(stages):
        x = xs[i]
        cls = "done" if i == 0 else "now" if i == 1 else "next"
        parts.append(f'<g class="in" style="animation-delay:{.1+i*.12:.2f}s">')
        if cls == "now":
            parts.append(f'<circle cx="{x}" cy="{y}" r="16" class="halo"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="9" class="st {cls}"/>')
        parts.append(f'<text class="sn {cls}" x="{x}" y="{y+42}" text-anchor="middle">{esc(name)}</text>'
                     f'<text class="sl" x="{x}" y="{y+64}" text-anchor="middle">{esc(l1)}</text>'
                     f'<text class="sl" x="{x}" y="{y+84}" text-anchor="middle">{esc(l2)}</text></g>')
    parts.append(f'<g class="in" style="animation-delay:.8s"><text class="here" x="{xs[1]}" y="{y-32}" text-anchor="middle">estou aqui</text>'
                 f'<path d="M{xs[1]-5},{y-24} L{xs[1]},{y-18} L{xs[1]+5},{y-24}" class="arrow"/></g>')
    css = f'''.rail {{ stroke: {t['border']}; stroke-width: 3; stroke-dasharray: 2 6; stroke-linecap: round; }}
  .prog {{ stroke: url(#gl); stroke-width: 3; stroke-linecap: round; stroke-dasharray: 215; animation: draw 1.6s .3s ease-out both; }}
  @keyframes draw {{ from {{ stroke-dashoffset: 215; }} to {{ stroke-dashoffset: 0; }} }}
  .st {{ stroke-width: 2; }}
  .st.done {{ fill: {t['a1']}; stroke: {t['a1']}; }}
  .st.now {{ fill: {t['bg']}; stroke: {t['a2']}; stroke-width: 3; }}
  .st.next {{ fill: {t['bg']}; stroke: {t['border']}; }}
  .halo {{ fill: {t['a2']}; opacity: .25; animation: halo 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes halo {{ 0% {{ transform: scale(.6); opacity: .45; }} 100% {{ transform: scale(1.6); opacity: 0; }} }}
  .sn {{ font: 700 17px {FONT}; fill: {t['text']}; }} .sn.next {{ fill: {t['muted']}; }}
  .sl {{ font: 400 13.5px {FONT}; fill: {t['muted']}; }}
  .here {{ font: 700 13px {MONO}; fill: {t['a2']}; }}
  .arrow {{ fill: none; stroke: {t['a2']}; stroke-width: 2; animation: bob 1.4s ease-in-out infinite; }}
  @keyframes bob {{ 50% {{ transform: translateY(3px); }} }}'''
    return card(t, 310, "03", "Trilha AI Engineer", "".join(parts), css,
                sub="Onde estou na função. Cada etapa termina com um projeto público.")


def rodape(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="90" viewBox="0 0 1200 90" role="img" aria-label="Só entra aqui o que está publicado, funcionando e que eu consigo explicar.">
<defs><linearGradient id="g" x1="0" x2="1">
  <stop offset="0" stop-color="{t['a1']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/>
</linearGradient></defs>
<style>
  .s {{ font: 500 15px {MONO}; fill: {t['muted']}; }}
  .sweep {{ animation: sweep 4s ease-in-out infinite; }}
  @keyframes sweep {{ 0% {{ transform: translateX(-500px); }} 100% {{ transform: translateX(1200px); }} }}
</style>
<rect x="0" y="20" width="1200" height="1" fill="{t['border']}"/>
<rect class="sweep" x="0" y="19" width="400" height="3" fill="url(#g)"/>
<text class="s" x="600" y="64" text-anchor="middle">Só entra aqui o que está publicado, funcionando e que eu consigo explicar.</text>
</svg>
'''


os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for name, t in THEMES.items():
    for kind, fn in (("header", header), ("quem-sou", quem_sou), ("projetos", projetos), ("trilha", trilha), ("rodape", rodape)):
        with open(os.path.join(OUT, "assets", f"{kind}-{name}.svg"), "w") as f:
            f.write(fn(t))
print("ok")
