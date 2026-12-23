# -*- coding: utf-8 -*-
"""BioLab 2D 卡通探索遊戲｜Python + Gradio + HTML/CSS/JavaScript
GitHub 參考：akhaliq/gradio-game（Gradio HTML 遊戲畫面概念）
Gradio 官方文件：自訂 CSS / JavaScript
本專題重新設計遊戲場景與規則，並保留 Python 作為任務、計分與關卡狀態後端。
"""
from pathlib import Path
import gradio as gr
import json, html

BASE = Path(__file__).parent
ASSET = BASE / "assets"

LEVELS = [
 {"room":"DNA基因實驗室","sample":"DNA片段","emoji":"🧬","fact":"DNA 是由核苷酸組成的雙股螺旋分子，負責儲存遺傳資訊。","q":"DNA 的主要功能是什麼？","opts":["儲存遺傳資訊","製造細胞壁","分解陽光"],"a":0,"pos":[5,3]},
 {"room":"細胞觀察室","sample":"細胞切片","emoji":"🔬","fact":"真核細胞的細胞核含有大部分遺傳物質；細胞膜參與物質進出調控。","q":"真核細胞中，哪個構造通常含有大部分 DNA？","opts":["細胞核","細胞膜","液泡"],"a":0,"pos":[2,6]},
 {"room":"微生物研究室","sample":"菌落培養皿","emoji":"🦠","fact":"微生物種類多樣，包含細菌、古菌、真菌及部分藻類；並非所有微生物都會致病。","q":"下列哪個敘述正確？","opts":["所有微生物都會致病","部分微生物可應用於食品與研究","微生物都只能在人體生存"],"a":1,"pos":[8,5]},
 {"room":"植物組織培養室","sample":"植物芽體","emoji":"🌱","fact":"植物組織培養通常在無菌條件下，利用培養基與植物材料誘導組織生長。","q":"植物組織培養的重要基本條件之一是？","opts":["無菌操作","強烈日曬","完全不需要培養基"],"a":0,"pos":[4,2]},
 {"room":"基因工程應用室","sample":"重組質體","emoji":"🧫","fact":"基因工程可用於研究基因功能及生物科技應用，也需要評估安全、倫理與環境影響。","q":"討論基因工程時，除了技術效果，也應考量什麼？","opts":["安全、倫理與環境影響","只看操作速度","完全不需評估風險"],"a":0,"pos":[6,7]},
]

def fresh(name):
    return {"name":(name or "研究員").strip() or "研究員","lv":0,"x":1,"y":1,
            "samples":[],"score":0,"collected":False,"answered":False,"done":False,
            "message":"歡迎來到 BioLab！使用方向鍵探索實驗室，找到發光樣本。"}

def current(s): return LEVELS[min(s["lv"],4)]

def hud(s):
    return f"""<div class="hud">
      <div><small>RESEARCHER</small><b>🧑‍🔬 {html.escape(s['name'])}</b></div>
      <div><small>STAGE</small><b>{'完成' if s['done'] else f'{s["lv"]+1} / 5'}</b></div>
      <div><small>SAMPLES</small><b>🧪 {len(s['samples'])} / 5</b></div>
      <div><small>SCORE</small><b>⭐ {s['score']} / 500</b></div>
    </div>"""

def render(s):
    if s["done"]:
        return hud(s)+"""<div class="finish"><div class="trophy">🏆</div><h1>任務完成！</h1>
        <p>五個研究區域已完成樣本建檔。</p><div class="final-score">"""+str(s["score"])+""" / 500 分</div>
        <p>研究員 """+html.escape(s["name"])+"""，恭喜完成 BioLab 探索任務！</p></div>"""
    lv=current(s); px,py=lv["pos"]
    cells=[]
    for y in range(9):
        for x in range(11):
            if (x,y)==(s["x"],s["y"]): content='<span class="player">🧑‍🔬</span>'; cls="tile player-tile"
            elif (x,y)==(px,py) and not s["collected"]: content='<span class="sample">✦ '+lv["emoji"]+'</span>'; cls="tile sample-tile"
            elif (x+y)%5==0: content='<span class="decor">✧</span>'; cls="tile decor-tile"
            else: content=""; cls="tile"
            cells.append(f'<div class="{cls}">{content}</div>')
    map_html="".join(cells)
    sample_list="".join(f'<span class="chip">{e}</span>' for e in s["samples"]) or '<span class="muted">尚未收集樣本</span>'
    return f"""{hud(s)}
    <div class="game-layout">
      <section class="scene-panel">
        <div class="room-title"><span>🧬 BIOLAB FACILITY</span><b>{lv['room']}</b><span>LEVEL {s['lv']+1:02d}</span></div>
        <div class="game-map">{map_html}</div>
        <div class="scene-foot"><span>🧑‍🔬 研究員</span><span>✦ 樣本掃描點</span><span>移動：方向鍵 / WASD</span></div>
      </section>
      <aside class="side-panel">
        <div class="side-card"><small>MISSION / 任務</small><h3>{lv['emoji']} 收集{lv['sample']}</h3>
        <p>前往地圖上的發光樣本位置，靠近後按「E」或掃描按鈕。</p>
        <div class="progress"><i style="width:{len(s['samples'])*20}%"></i></div><small>總收集進度 {len(s['samples'])}/5</small></div>
        <div class="side-card"><small>COLLECTION / 樣本收藏</small><div class="collection">{sample_list}</div></div>
        <div class="side-card"><small>LAB ASSISTANT / AI 助理</small><p>{html.escape(s['message'])}</p></div>
      </aside>
    </div>"""

CSS = """
.gradio-container{max-width:1400px!important;background:radial-gradient(circle at 50% 0%,#173e60,#07182c 70%)!important;color:#eaf8ff!important}
#biolab-shell{font-family:ui-sans-serif,system-ui,"Noto Sans TC",sans-serif;color:#eaf8ff}
#biolab-shell .hud{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0 18px}
#biolab-shell .hud>div,.side-card{background:linear-gradient(145deg,#173c5c,#102b45);border:1px solid #3d83a7;border-radius:16px;padding:13px 16px;box-shadow:0 8px 22px #020b1680}
#biolab-shell small{display:block;color:#8edfff;font-size:11px;letter-spacing:1.5px}
#biolab-shell .hud b{display:block;font-size:19px;margin-top:4px}
#biolab-shell .game-layout{display:grid;grid-template-columns:minmax(0,2fr) minmax(230px,.8fr);gap:16px}
#biolab-shell .scene-panel{background:#102d49;border:2px solid #4ecdf2;border-radius:20px;padding:15px;box-shadow:0 0 28px #29bde633}
#biolab-shell .room-title{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:12px;color:#a8eaff;font-size:12px}
#biolab-shell .room-title b{font-size:19px;color:white}
#biolab-shell .game-map{display:grid;grid-template-columns:repeat(11,1fr);gap:5px;aspect-ratio:11/9;background:linear-gradient(140deg,#204d69,#163650);padding:12px;border-radius:14px;border:1px solid #4b9ab9}
#biolab-shell .tile{border-radius:9px;background:linear-gradient(145deg,#285675,#1b405e);border:1px solid #3a6d8c;display:flex;align-items:center;justify-content:center;min-width:0;min-height:0}
#biolab-shell .decor-tile{background:#1b3c58}.decor{color:#4b89a9;font-size:19px}
#biolab-shell .player-tile{background:#ffe0a8;box-shadow:0 0 16px #ffe0a8}
#biolab-shell .player{font-size:clamp(19px,3vw,34px);filter:drop-shadow(0 3px 2px #0008);animation:bob .7s infinite alternate}
#biolab-shell .sample-tile{background:#285a70;box-shadow:inset 0 0 16px #52e8ff,0 0 15px #52e8ff;animation:pulse 1.1s infinite alternate}
#biolab-shell .sample{font-size:clamp(15px,2.4vw,27px);color:#fff;text-shadow:0 0 10px #68eaff}
#biolab-shell .scene-foot{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;color:#b8e9fb;font-size:12px;padding:12px 4px 2px}
#biolab-shell .side-panel{display:flex;flex-direction:column;gap:12px}
#biolab-shell .side-card h3{margin:8px 0;color:white;font-size:18px}
#biolab-shell .side-card p{color:#c5e5f5;line-height:1.6;font-size:14px}
#biolab-shell .progress{height:9px;background:#071a2a;border-radius:20px;overflow:hidden;margin:14px 0 6px}
#biolab-shell .progress i{display:block;height:100%;background:linear-gradient(90deg,#45caff,#9cf6d4);border-radius:20px}
#biolab-shell .collection{display:flex;gap:7px;flex-wrap:wrap;margin-top:10px}
#biolab-shell .chip{background:#214c65;border:1px solid #65c8e9;border-radius:12px;padding:8px;font-size:23px}
#biolab-shell .muted{color:#94b7ca;font-size:13px}
#biolab-shell .finish{text-align:center;padding:65px 20px;background:linear-gradient(145deg,#164568,#102b47);border:2px solid #75e4ff;border-radius:22px;margin-top:15px}
#biolab-shell .trophy{font-size:75px} #biolab-shell .finish h1{font-size:38px;color:#a7efff}
#biolab-shell .final-score{font-size:36px;color:#ffe08a;font-weight:800;margin:18px}
@keyframes pulse{to{filter:brightness(1.5);transform:scale(.97)}} @keyframes bob{to{transform:translateY(-4px)}}
@media(max-width:850px){#biolab-shell .game-layout{grid-template-columns:1fr}#biolab-shell .hud{grid-template-columns:repeat(2,1fr)}}
"""

KEY_JS = r"""
() => {
  if (window.bioLabKeysReady) return;
  window.bioLabKeysReady = true;
  const clickId = (id) => {
    const root = document.querySelector('#'+id);
    const btn = root && root.querySelector('button');
    if (btn) btn.click();
  };
  document.addEventListener('keydown', (e) => {
    const tag = (document.activeElement && document.activeElement.tagName || '').toLowerCase();
    if (['input','textarea','select'].includes(tag)) return;
    const map = {'ArrowUp':'bio-up','w':'bio-up','ArrowDown':'bio-down','s':'bio-down',
                 'ArrowLeft':'bio-left','a':'bio-left','ArrowRight':'bio-right','d':'bio-right',
                 'e':'bio-scan',' ':'bio-scan'};
    const id = map[e.key] || map[e.key.toLowerCase()];
    if (id) { e.preventDefault(); clickId(id); }
  });
}
"""

def move(state, dx, dy):
    s=dict(state)
    if s["done"]: return s, render(s)
    s["x"]=max(0,min(10,s["x"]+dx)); s["y"]=max(0,min(8,s["y"]+dy))
    lv=current(s)
    if [s["x"],s["y"]]==lv["pos"] and not s["collected"]:
        s["message"]="抵達樣本掃描點！按 E 或「掃描／收集」取得樣本。"
    else: s["message"]="探索中：尋找地圖上的發光樣本。"
    return s,render(s)

def scan(state):
    s=dict(state)
    if s["done"]: return s,render(s),"遊戲已結束。"
    lv=current(s)
    if [s["x"],s["y"]]!=lv["pos"]:
        s["message"]="還沒到達發光樣本位置，請繼續移動。"
        return s,render(s),s["message"]
    if s["collected"]:
        return s,render(s),"樣本已收集，請完成右側知識問答。"
    s["collected"]=True; s["samples"].append(lv["sample"])
    s["message"]=f"成功收集{lv['sample']}！請完成下方知識挑戰。"
    return s,render(s),s["message"]

def answer(state, choice):
    s=dict(state)
    if s["done"]: return s,render(s),"遊戲已結束。"
    lv=current(s)
    if not s["collected"]: return s,render(s),"請先收集本關樣本。"
    if s["answered"]: return s,render(s),"本關已作答，請進入下一關。"
    ok=lv["opts"].index(choice)==lv["a"]
    s["answered"]=True
    if ok: s["score"]+=100; msg="答對了！獲得 100 分。可以進入下一關。"
    else: msg=f"再接再厲！正確答案是「{lv['opts'][lv['a']]}」。本關仍可繼續。"
    s["message"]=msg
    return s,render(s),msg

def next_stage(state):
    s=dict(state)
    if s["done"]: return s,render(s),gr.update(),gr.update(), "已完成全部關卡！"
    if not(s["collected"] and s["answered"]):
        return s,render(s),gr.update(),gr.update(),"請先收集樣本並完成知識問答。"
    if s["lv"]==4:
        s["done"]=True
        return s,render(s),gr.update(choices=["任務完成"],value="任務完成"),gr.update(value="五關全部完成！"),"🎉 BioLab 任務完成！"
    s["lv"]+=1; s["x"]=1; s["y"]=1; s["collected"]=False; s["answered"]=False
    lv=current(s); s["message"]="新區域已解鎖！尋找發光樣本。"
    return s,render(s),gr.update(choices=lv["opts"],value=lv["opts"][0]),gr.update(value=lv["q"]),s["message"]

def start(name):
    s=fresh(name)
    lv=current(s)
    return s,render(s),gr.update(choices=lv["opts"],value=lv["opts"][0]),lv["q"],"歡迎加入 BioLab！"

def build():
    with gr.Blocks(title="BioLab 2D 生物科技探索遊戲",css=CSS) as demo:
        state=gr.State(fresh("研究員"))
        gr.Markdown("# 🧬 BioLab｜生物科技神秘樣本探索遊戲\n### 2D 卡通實驗室探索・五個研究區域・收集樣本解鎖知識")
        with gr.Row():
            name=gr.Textbox(label="研究員姓名",value="研究員",scale=3)
            start_btn=gr.Button("🚀 開始／重新開始",variant="primary",scale=1)
        screen=gr.HTML(render(fresh("研究員")),elem_id="biolab-shell")
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 🎮 角色操作")
                up=gr.Button("⬆️ 上移",elem_id="bio-up")
                with gr.Row():
                    left=gr.Button("⬅️ 左移",elem_id="bio-left")
                    scan_btn=gr.Button("🔎 掃描／E",variant="primary",elem_id="bio-scan")
                    right=gr.Button("➡️ 右移",elem_id="bio-right")
                down=gr.Button("⬇️ 下移",elem_id="bio-down")
                gr.Markdown("鍵盤：方向鍵或 WASD 移動；E／空白鍵掃描。")
            with gr.Column(scale=1):
                gr.Markdown("### 🧠 本關知識挑戰")
                fact=gr.Markdown("開始遊戲後顯示本關題目。")
                choice=gr.Radio(choices=LEVELS[0]["opts"],label="選擇答案",value=LEVELS[0]["opts"][0])
                submit=gr.Button("送出答案")
                feedback=gr.Markdown("")
                next_btn=gr.Button("➡️ 下一關",variant="primary")
        def sync_fact(s):
            if s["done"]: return "### 🏆 五關完成！",gr.update(choices=["任務完成"],value="任務完成")
            lv=current(s)
            return f"**知識卡：** {lv['fact']}\\n\\n**問題：** {lv['q']}",gr.update(choices=lv["opts"],value=lv["opts"][0])
        start_btn.click(start,[name],[state,screen,choice,fact,feedback]).then(sync_fact,[state],[fact,choice])
        up.click(lambda s:move(s,0,-1),[state],[state,screen])
        down.click(lambda s:move(s,0,1),[state],[state,screen])
        left.click(lambda s:move(s,-1,0),[state],[state,screen])
        right.click(lambda s:move(s,1,0),[state],[state,screen])
        scan_btn.click(scan,[state],[state,screen,feedback])
        submit.click(answer,[state,choice],[state,screen,feedback])
        next_btn.click(next_stage,[state],[state,screen,choice,fact,feedback])
        demo.load(fn=None,js=KEY_JS)
    return demo

if __name__=="__main__":
    build().launch(share=True)
