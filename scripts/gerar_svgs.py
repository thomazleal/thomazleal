"""Gera os SVGs animados do perfil (cabeçalho e fluxo RAG), versões clara e escura."""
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

PHRASES = ["Construo aplicações com IA generativa",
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


def flow(t):
    def pill(x, y, w, h, lab, cls="node", rx=None):
        rx = h / 2 if rx is None else rx
        lines = lab.split("|")
        ty = y + h / 2 + 5 - (len(lines) - 1) * 9
        tx = "".join(f'<tspan x="{x+w/2}" dy="{0 if i==0 else 18}">{l}</tspan>' for i, l in enumerate(lines))
        return f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/><text x="{x+w/2}" y="{ty}" text-anchor="middle">{tx}</text></g>'

    nodes = [
        pill(40, 110, 140, 40, "Pergunta"),
        pill(230, 110, 190, 40, "Busca nos documentos", rx=8),
        '<g class="node"><polygon points="455,130 530,72 605,130 530,188"/>'
        '<text x="530" y="126" text-anchor="middle"><tspan x="530">Achou trecho</tspan><tspan x="530" dy="18">relevante?</tspan></text></g>',
        pill(670, 40, 200, 50, "Gera resposta|com o LLM", rx=8),
        pill(910, 40, 200, 50, "Resposta + fonte citada", "node good"),
        pill(670, 170, 250, 50, "Não tenho essa informação", "node warn"),
        pill(960, 170, 210, 50, "Avaliação:|acerto e citação", "node eval", rx=10),
    ]
    edges = ["M180,130 H230", "M420,130 H455", "M530,72 V65 H670", "M870,65 H910",
             "M1010,90 V170", "M530,188 V195 H670", "M920,195 H960"]
    yes = "M110,130 H530 V65 H1010 V195"
    no = "M110,130 H530 V195 H1065"
    body = f'''<g transform="translate(0,96)">
{''.join(f'<path class="flow" d="{d}"/>' for d in edges)}
<text class="lab" x="585" y="58" fill="{t['ok']}">sim</text>
<text class="lab" x="585" y="214" fill="{t['warn']}">não</text>
<circle r="6" fill="{t['ok']}"><animateMotion dur="6s" repeatCount="indefinite" path="{yes}"/></circle>
<circle r="6" fill="{t['warn']}"><animateMotion dur="6s" begin="-3s" repeatCount="indefinite" path="{no}"/></circle>
{''.join(nodes)}
</g>'''
    css = f'''
  .node rect, .node polygon {{ fill: {t['panel']}; stroke: {t['border']}; stroke-width: 1.2; }}
  .node text {{ font: 600 14px {FONT}; fill: {t['text']}; }}
  .good rect {{ stroke: {t['ok']}; }}
  .warn rect {{ stroke: {t['warn']}; }}
  .eval rect {{ stroke: url(#g); stroke-width: 1.6; }}
  .flow {{ fill: none; stroke: {t['muted']}; stroke-width: 1.4; stroke-dasharray: 5 6; animation: dash 1s linear infinite; }}
  .lab {{ font: 600 12px {MONO}; }}'''
    return card(t, 340, "03", "Como uma resposta nasce nos meus projetos", body, css)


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


def quem_sou(t):
    lines = ["Tenho **3 anos de experiência em tecnologia**, com atendimento a usuários, treinamentos, indicadores",
             "e dashboards em Power BI. Isso me deu o olhar de quem já viu sistema falhar na mão de quem usa,",
             "e é por isso que me importo com **testar e medir**, não só com a demo funcionando.",
             None,
             "Sou formado em **Análise e Desenvolvimento de Sistemas (UniCEUB)** e estou cursando pós-graduação.",
             "Uso ferramentas de IA para desenvolver, leio e reviso o que elas geram, e publico aqui os projetos que construo."]
    y, parts = 136, []
    for i, l in enumerate(lines):
        if l is None:
            y += 16
            continue
        parts.append(f'<text class="p in" x="104" y="{y}" style="animation-delay:{.1+i*.12:.2f}s">{rich(l)}</text>')
        y += 31
    body = f'<rect x="80" y="114" width="4" height="{y-124}" rx="2" fill="url(#g)"/>' + "".join(parts)
    css = f'''.p {{ font: 400 17.5px {FONT}; fill: {t['muted']}; }}
  .b {{ font-weight: 700; fill: {t['text']}; }}'''
    return card(t, y + 22, "01", "Quem sou", body, css)


def trabalho(t):
    items = [("Medir antes de afirmar", ["Perguntas de teste e taxa de", "acerto no README, inclusive", "o que errou."]),
             ("Citar a fonte", ["Resposta sem fonte é recusa,", "não chute."]),
             ("Plano B", ["Se o sistema não sabe, diz que", "não sabe e passa para uma", "pessoa."]),
             ("Ler o que a IA escreve", ["Código que não consigo", "explicar não entra no", "repositório."])]
    w, gap, x0, y0, h = 245, 20, 80, 116, 200
    icons = [
        # barras que sobem e descem (medir)
        lambda cx, cy: "".join(
            f'<rect x="{cx-13+i*10}" y="{cy-4}" width="6" height="14" rx="1.5" class="ico-f" style="transform-box:fill-box;transform-origin:bottom;animation:bar 2.4s {i*.3:.1f}s ease-in-out infinite"/>'
            for i in range(3)),
        # documento com linha destacada (fonte)
        lambda cx, cy: f'<rect x="{cx-10}" y="{cy-13}" width="20" height="26" rx="3" class="ico-s"/>'
                       + "".join(f'<line x1="{cx-5}" x2="{cx+5}" y1="{cy-6+i*6}" y2="{cy-6+i*6}" class="ico-s" style="animation:pulse 2.4s {i*.8:.1f}s infinite"/>' for i in range(3)),
        # caminho que se divide (plano B)
        lambda cx, cy: f'<path d="M{cx-12},{cy} H{cx-2} L{cx+10},{cy-9} M{cx-2},{cy} L{cx+10},{cy+9}" class="ico-s flowi"/>'
                       f'<circle cx="{cx+10}" cy="{cy-9}" r="2.5" class="ico-f"/><circle cx="{cx+10}" cy="{cy+9}" r="2.5" fill="{t["warn"]}"/>',
        # lupa que passeia (ler)
        lambda cx, cy: f'<g style="animation:scan 3s ease-in-out infinite"><circle cx="{cx-3}" cy="{cy-3}" r="8" class="ico-s"/>'
                       f'<line x1="{cx+3}" y1="{cy+3}" x2="{cx+11}" y2="{cy+11}" class="ico-s"/></g>',
    ]
    parts = []
    for i, (title, desc) in enumerate(items):
        x = x0 + i * (w + gap)
        cx, cy = x + 44, y0 + 46
        d = "".join(f'<text class="d" x="{x+24}" y="{y0+120+j*21}">{esc(l)}</text>' for j, l in enumerate(desc))
        parts.append(f'''<g class="c" style="animation-delay:{.15+i*.15:.2f}s">
<rect x="{x}" y="{y0}" width="{w}" height="{h}" rx="12" class="box"/>
<circle cx="{cx}" cy="{cy}" r="22" class="ring"/>
{icons[i](cx, cy)}
<text class="t" x="{x+24}" y="{y0+96}">{esc(title)}</text>{d}</g>''')
    css = f'''.box {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .ring {{ fill: none; stroke: url(#g); stroke-width: 1.6; }}
  .ico-s {{ fill: none; stroke: {t['a1']}; stroke-width: 2; stroke-linecap: round; }}
  .ico-f {{ fill: {t['a1']}; }}
  .flowi {{ stroke-dasharray: 4 3; animation: dash 1.2s linear infinite; }}
  .t {{ font: 700 17px {FONT}; fill: {t['text']}; }}
  .d {{ font: 400 14.5px {FONT}; fill: {t['muted']}; }}
  .c {{ animation: pop .6s ease-out both; transform-box: fill-box; transform-origin: center; }}
  @keyframes bar {{ 0%,100% {{ transform: scaleY(.5); }} 50% {{ transform: scaleY(1.3); }} }}
  @keyframes scan {{ 0%,100% {{ transform: translateX(-3px); }} 50% {{ transform: translateX(4px); }} }}'''
    return card(t, y0 + h + 40, "02", "Como eu trabalho", "".join(parts), css)


def projetos(t):
    rows = [("Currículo conversacional", ["RAG sobre a minha carreira, só com fatos verificados,", "citando a fonte e recusando o que não sabe"]),
            ("RAG com citação e avaliação", ["busca em texto público, citação, recusa, taxa de acerto"]),
            ("Agente de triagem de chamados", ["ferramentas, classificação, plano B para humano, logs (dados sintéticos)"]),
            ("Extração de dados de documentos", ["saída estruturada, validação, taxa de acerto"]),
            ("Assistente HL7 / FHIR", ["leitura e validação de mensagens de saúde sintéticas"])]
    y, rh, parts = 140, 64, []
    for i, (name, desc) in enumerate(rows):
        ry = y + i * (rh + 10)
        mid = ry + rh / 2
        dy = mid + 5 - (len(desc) - 1) * 10
        d = "".join(f'<text class="d" x="450" y="{dy+j*20}">{esc(l)}</text>' for j, l in enumerate(desc))
        parts.append(f'''<g class="in" style="animation-delay:{.1+i*.12:.2f}s">
<rect x="80" y="{ry}" width="1040" height="{rh}" rx="12" class="row"/>
<text class="n" x="104" y="{mid+5}">{i+1:02d}</text>
<text class="pn" x="148" y="{mid+5}">{esc(name)}</text>{d}
<rect x="1000" y="{mid-14}" width="96" height="28" rx="14" class="pill"/>
<circle cx="1018" cy="{mid}" r="4" class="pd" style="animation-delay:{i*.4:.1f}s"/>
<text class="st" x="1030" y="{mid+5}">a fazer</text></g>''')
    css = f'''.row {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .n {{ font: 700 14px {MONO}; fill: url(#g); }}
  .pn {{ font: 700 16px {FONT}; fill: {t['text']}; }}
  .d {{ font: 400 14.5px {FONT}; fill: {t['muted']}; }}
  .pill {{ fill: none; stroke: {t['border']}; stroke-dasharray: 4 4; animation: dash 1.6s linear infinite; }}
  .pd {{ fill: {t['warn']}; animation: pulse 1.6s ease-in-out infinite; }}
  .st {{ font: 600 13px {MONO}; fill: {t['muted']}; }}'''
    h = y + len(rows) * (rh + 10) + 30
    return card(t, h, "04", "Em construção", "".join(parts), css,
                sub="Projetos públicos, um de cada vez. A tabela muda quando cada um sai.")


def foco(t):
    groups = [("IA aplicada", ["LLMs", "Generative AI", "RAG", "Agentes de IA"]),
              ("Dados e integração", ["APIs REST", "SQL", "Power BI"]),
              ("Ferramentas", ["Git", "GitHub", "VS Code", "Markdown"])]
    y, parts, k = 124, [], 0
    for gi, (label, chips) in enumerate(groups):
        parts.append(f'<text class="gl" x="80" y="{y+22}">{esc(label)}</text>')
        x = 290
        for c in chips:
            w = round(len(c) * 9.2 + 32)
            parts.append(f'<g class="chip{" hl" if gi == 0 else ""}" style="animation-delay:{.1+k*.07:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="34" rx="17"/>'
                         f'<text x="{x+w/2}" y="{y+22}" text-anchor="middle">{esc(c)}</text></g>')
            x += w + 12
            k += 1
        y += 54
    css = f'''.gl {{ font: 700 16px {FONT}; fill: {t['text']}; }}
  .chip rect {{ fill: {t['panel']}; stroke: {t['border']}; }}
  .hl rect {{ stroke: url(#g); stroke-width: 1.4; }}
  .chip text {{ font: 600 14px {MONO}; fill: {t['text']}; }}
  .chip {{ animation: pop .5s ease-out both; transform-box: fill-box; transform-origin: center; }}'''
    return card(t, y + 20, "05", "Foco técnico", "".join(parts), css)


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
    for kind, fn in (("header", header), ("quem-sou", quem_sou), ("trabalho", trabalho), ("fluxo", flow),
                     ("projetos", projetos), ("foco", foco), ("rodape", rodape)):
        with open(os.path.join(OUT, "assets", f"{kind}-{name}.svg"), "w") as f:
            f.write(fn(t))
print("ok")
