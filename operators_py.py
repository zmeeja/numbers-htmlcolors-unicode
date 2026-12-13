"""Генерирует operators_py.html: таблицу сравнения операторов == и is."""
from html import escape
from pathlib import Path

# Значения храним как исходный код: каждый eval создаёт объект заново,
# поэтому x1 и x2 совпадают по `is`, только если Python сам переиспользует объект.
SOURCES = [
    'None', '...', 'NotImplemented',
    '0', '1', '256', '257', '0.0', '1.0', '0j', '1+0j',
    'float("inf")', 'float("nan")',
    'False', 'True',
    '""', '"0"', '"1"', '"False"', '"True"', 'b""', 'b"1"',
    '[]', '[[]]', '[0]', '[1]',
    '()', '(0,)', '(1,)',
    '{}', '[{}]', 'set()', 'frozenset()',
    'lambda: None', 'object()', 'int',
]

TYPE_COLORS = {
    'NoneType': 'gray',
    'ellipsis': 'silver',
    'NotImplementedType': 'darkgray',
    'int': 'red',
    'float': 'crimson',
    'complex': 'fuchsia',
    'bool': 'blue',
    'str': 'limegreen',
    'bytes': 'olive',
    'list': 'darkturquoise',
    'tuple': 'teal',
    'dict': 'purple',
    'set': 'saddlebrown',
    'frozenset': 'chocolate',
    'function': 'black',
    'object': 'orange',
    'type': 'navy',
}

CSS = """
.row { display: flex; }
.cell, .head-row, .head-col { box-sizing: border-box; flex: none; }
.cell { width: 30px; height: 30px; border-radius: 5px; background: #c0c0c0; }
.head-row { width: 130px; height: 30px; line-height: 30px; text-align: right; white-space: nowrap; }
.head-col { width: 30px; height: 130px; line-height: 30px; white-space: nowrap;
            writing-mode: vertical-rl; transform: rotate(180deg); }
.eq { background: lightgreen; }
.is { background: green; }
.self-eq { border: 2px solid black; }
.self-is { border: 2px solid red; }
.legend { border-radius: 5px; padding: 0 4px; }
"""


def make_values():
    return [eval(src) for src in SOURCES]


def color(value):
    return TYPE_COLORS.get(type(value).__name__, 'black')


def cell(i, j, x1, x2):
    classes = ['cell']
    # порядок в CSS важен: .is перекрывает .eq, а .self-is перекрывает .self-eq
    if x1[i] == x2[j]:
        classes.append('eq')
    if x1[i] is x2[j]:
        classes.append('is')
    if x1[i] == x1[j]:
        classes.append('self-eq')
    if x1[i] is x1[j]:
        classes.append('self-is')
    title = escape(f'x1: {SOURCES[i]}   x2: {SOURCES[j]}')
    return f'<div class="{" ".join(classes)}" title="{title}"></div>'


def header(src, value, css_class):
    return f'<div class="{css_class}" style="color: {color(value)}">&nbsp;{escape(src)}&nbsp;</div>'


def build_html():
    x1, x2 = make_values(), make_values()

    top = '<div class="head-row"></div>' + ''.join(
        header(s, v, 'head-col') for s, v in zip(SOURCES, x2))
    rows = [f'<div class="row">{top}</div>']
    for i, src in enumerate(SOURCES):
        cells = ''.join(cell(i, j, x1, x2) for j in range(len(x2)))
        rows.append(f'<div class="row">{header(src, x1[i], "head-row")}{cells}</div>')

    types = {type(v).__name__: color(v) for v in x1}
    type_legend = ', '.join(
        f'<span style="color: {c}">{name}</span>' for name, c in types.items())
    table = '\n'.join(rows)

    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>python operators</title>
<style>{CSS}</style>
</head>
<body>
<div>
    <a href="index.html">index</a>
    <a href="num_col_uni.html">numbers-htmlcolors-unicode</a>
    <a href="latex-converter.html">latex-converter</a>
    <a href="operators_js.html">js operators</a>
    <a href="operators_py.html">python operators</a>
</div>
<h1>python operators:
    <span class="legend" style="background: lightgreen">x1 == x2</span>,
    <span class="legend" style="background: green">x1 is x2</span>,
    <span class="legend self-eq">x1 == x1</span>
    <span class="legend self-is">x1 is x1</span>
</h1>
<p>значения <code>type(x).__name__</code>: {type_legend}</p>
{table}
</body>
</html>
"""


if __name__ == '__main__':
    path = Path(__file__).with_name('operators_py.html')
    path.write_text(build_html(), encoding='utf-8')
    print(f'Сохранено: {path}')
