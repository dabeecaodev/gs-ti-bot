from flask import Flask, request, jsonify
import random, time

app = Flask(__name__)

INDEX_HTML = '''<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<title>Bot Giáo sư Tí</title>
<style>
body{font-family:sans-serif;background:#0f172a;color:#eee;max-width:600px;margin:40px auto;padding:0 16px}
#chat{background:#1e293b;border-radius:12px;padding:16px;height:400px;overflow-y:auto}
.msg{margin:8px 0;padding:10px 14px;border-radius:10px;max-width:80%}
.user{background:#3b82f6;margin-left:auto}
.bot{background:#334155}
#row{display:flex;gap:8px;margin-top:12px}
input{flex:1;padding:10px;border-radius:8px;border:none}
button{padding:10px 18px;border:none;border-radius:8px;background:#3b82f6;color:#fff;cursor:pointer}
</style></head><body>
<h3>🤖 Bot Giáo sư Tí — demo Render</h3>
<div id="chat"></div>
<div id="row"><input id="t" placeholder="Gõ gì đó..." onkeydown="if(event.key=='Enter')send()">
<button onclick="send()">Gửi</button></div>
<script>
function add(t,cls){const d=document.createElement('div');d.className='msg '+cls;d.textContent=t;
chat.appendChild(d);chat.scrollTop=chat.scrollHeight}
async function send(){const t=document.getElementById('t');if(!t.value)return;
add(t.value,'user');const v=t.value;t.value='';
const r=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({message:v})});const j=await r.json();add(j.reply,'bot');}
add("Chào đồng chí! Gõ 'giúp' để xem tôi biết gì 🤖",'bot');
</script></body></html>'''

def bot_reply(msg: str) -> str:
    m = msg.lower().strip()
    if not m:
        return "Đồng chí nói gì đó? 😄"
    if any(k in m for k in ("xin chào", "chào", "hello", "hi")):
        return "Chào đồng chí! Giáo sư Tí online đây 🤖"
    if "thời tiết" in m:
        return "Bản demo chưa có API thời tiết, nhưng hôm nay miền Bắc đang rét đậm 🥶"
    if "tên" in m:
        return "Tôi là bot demo của Giáo sư Tí, deploy bằng Render! 🚀"
    if "giờ" in m:
        return f"Máy chủ đang chạy, giờ UNIX: {int(time.time())}"
    if "thanks" in m or "cảm ơn" in m:
        return random.choice(["Không có gì đồng chí! 😎", "Báo công hôm nào 😄"])
    if "help" in m or "giúp" in m:
        return "Thử: chào / tên / thời tiết / giờ / giúp"
    return random.choice([
        f"Ủa '{msg}' gì đó đồng chí 🤔",
        "Gõ 'giúp' để xem tôi biết gì nha!",
    ])

@app.route("/")
def index():
    return INDEX_HTML

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    return jsonify(reply=bot_reply(data.get("message", "")))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
