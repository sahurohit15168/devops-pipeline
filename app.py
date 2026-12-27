from flask import Flask

app = Flask(__name__)

PAGE = """
<!doctype html>
<meta charset="utf-8">
<title>Rohit | DevOps</title>
<style>
  body { margin:0; min-height:100vh; display:flex; flex-direction:column;
    align-items:center; justify-content:center; color:white; font-family:sans-serif;
    background:linear-gradient(120deg,#ff6a00,#ee0979,#6a11cb,#2575fc);
    background-size:300% 300%; animation:flow 10s ease infinite; }
  .rocket { font-size:80px; animation:float 2s ease-in-out infinite; }
  .row { display:flex; flex-wrap:wrap; gap:20px; }
  .row div { padding:20px 30px; border-radius:50px; font-weight:bold;
    background:rgba(255,255,255,.2); animation:glow 4s infinite; }
  .row div:nth-child(2) { animation-delay:1s; }
  .row div:nth-child(3) { animation-delay:2s; }
  .row div:nth-child(4) { animation-delay:3s; }
  @keyframes flow { 50% { background-position:100% 50%; } }
  @keyframes float { 50% { transform:translateY(-25px); } }
  @keyframes glow { 12% { transform:scale(1.2); background:white; color:#6a11cb; }
    25% { transform:scale(1); } }
</style>
<div class="rocket">🚀</div>
<h1>Rohit's DevOps Pipeline</h1>
<p>From commit to container, automatically.</p>
<div class="row"><div>Code</div><div>Test</div><div>Build</div><div>Deploy</div></div>
"""

@app.route("/")
def home():
    return PAGE
