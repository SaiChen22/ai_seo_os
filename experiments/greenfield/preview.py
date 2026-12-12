"""An offline, fixed local executor. No model-provided markup, URLs, or commands."""
from pathlib import Path
from html import escape
import json

BOXES = [('A',22,16,9),('B',30,22,15),('C',40,25,12),('D',48,34,25)]


def render(action, question):
    label = {'table':'纸箱内尺寸速查','fit':'哪些纸箱能装下？','minimum':'能装下的最小纸箱'}[action]
    rows = ''.join(f'<tr><th>{key} 型</th><td>{a} × {b} × {c}</td><td>{a*b*c:,}</td></tr>'
                   for key,a,b,c in BOXES)
    widget = ''
    if action != 'table':
        script = (Path(__file__).parent/'packing.js').read_text(encoding='utf8')
        widget = f"""
        <form id="measure"><h2>输入包好后的外尺寸</h2>
        <div class="fields">{''.join(f'<label>{name}（厘米）<input type="number" required min="0.01" step="any" value="{v}"></label>' for name,v in zip('长宽高',[24,18,10]))}</div>
        <button>计算适合的箱型</button><output aria-live="polite"></output></form>
        <script>{script}
        const form = document.querySelector('form');
        function update() {{
          const sizes = [...form.querySelectorAll('input')].map(x=>x.valueAsNumber);
          const result = selectBoxes({json.dumps(BOXES)}, sizes, "{action}");
          form.querySelector('output').textContent = result === null ? '请填写三个正数' :
            result.length ? '匹配箱型　' + result.join('、') : '示例中没有合适的纸箱';
        }}
        form.addEventListener('submit', e => {{e.preventDefault(); update()}});
        form.addEventListener('input', update); update();
        </script>"""
    return f"""<!doctype html><html lang="zh-CN"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="robots" content="noindex,nofollow"><title>{label} · 本地演示</title>
    <style>
    *{{box-sizing:border-box}}body{{margin:0;background:#f4f5ee;color:#193d35;font:16px/1.6 system-ui,sans-serif}}
    main{{max-width:690px;margin:auto;padding:6vh 5%}}small{{color:#755022;font-weight:650}}
    h1{{font-size:clamp(26px,5vw,38px);margin:12px 0}}h2{{font-size:19px;margin:0 0 16px}}
    form,section{{margin:22px 0;background:white;border:1px solid #dde3d8;padding:22px;border-radius:14px}}
    .fields{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}}
    label{{font-size:13px}}input,button{{border:1px solid #bbcabc;font:inherit;border-radius:7px;padding:10px;width:100%}}
    input{{font-size:18px;margin-top:5px;color:#18342d}}button{{margin:18px 0;background:#0e5c49;color:white;cursor:pointer}}
    output{{display:block;color:#085a45;font-size:19px;font-weight:bold}}
    table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;border-bottom:1px solid #e4ebe5;padding:10px 0}}
    p{{color:#49635c;font-size:15px}}</style>
    <main><small>包装实验室　/　本地演示 · 虚构数据</small>
    <h1>{label}</h1><p>{escape(question)}</p>{widget}
    <section><h2>示例纸箱规格</h2><table><thead><tr><th>箱型</th><th>内尺寸（厘米）</th><th>容积（cm³）</th></tr></thead>
    <tbody>{rows}</tbody></table></section>
    <p>单件长方体，尺寸请包含缓冲材料和所需余量。允许直角旋转。将物品和箱子的三边各自从小到大排序，逐项不超出即可。最小按可用箱型的内体积计算。示例不含承重和运输限制。</p></main></html>"""
