"""HawiBot — interface web local de demonstração.

Coloque este arquivo junto de hawibot.py, modelo.py e dataset.csv.
Execute: python hawibot_web.py
O servidor local não realiza agendamentos ou acessa dados médicos.
"""
import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from hawibot import responder

HOST = "127.0.0.1"
PORT = 8502

HTML = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>HawiBot | Recepção digital</title>
<style>
:root {
  --ink:#122b37; --muted:#52707a; --teal:#086e68; --teal-dark:#084a4a;
  --line:#dbe7e5; --surface:#fff; --paper:#f1f5f3; --mint:#def3e9;
  --sans: "Segoe UI", system-ui, -apple-system, sans-serif;
}
* {box-sizing:border-box}
body {margin:0;font-family:var(--sans);color:var(--ink);background:var(--paper);
  background-image:radial-gradient(circle at 98% 0%,#e3efe8 0,transparent 31%);
  min-height:100vh;font-size:14px}
button,input {font:inherit}
button {cursor:pointer}
button:disabled {opacity:.55;cursor:not-allowed}
button:focus-visible,input:focus-visible {outline:3px solid #36bda7;outline-offset:3px}
a {color:inherit}
svg {width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}
.topbar {height:76px;background:rgba(255,255,255,.96);border-bottom:1px solid var(--line)}
.top-inner {max-width:1320px;margin:auto;height:100%;padding:0 36px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.brand {display:flex;align-items:center;gap:12px}
.brand-symbol {width:43px;height:43px;background:#0a5655;color:white;display:grid;place-items:center;border-radius:10px 2px 10px 2px;box-shadow:0 5px 12px #0b514c1a}
.brand-symbol svg {width:28px;height:28px;stroke-width:1.8}
.brand-name {font-size:24px;line-height:1;font-weight:750;letter-spacing:-1.1px}
.brand-name span {color:var(--teal)}
.brand-caption {font-size:11px;margin-top:6px;color:var(--muted);letter-spacing:.2px}
.top-right {display:flex;align-items:center;gap:20px}
.demo {display:flex;align-items:center;gap:8px;color:#35665f;font-size:12px;font-weight:650}
.status-dot {width:8px;height:8px;border-radius:50%;background:#1a9874;box-shadow:0 0 0 4px #52c5ac28}
.reset {display:flex;align-items:center;gap:8px;border:1px solid #ccddda;background:white;color:#244948;padding:9px 13px;border-radius:5px;font-weight:650}
.reset svg {width:17px;height:17px}
.reset:hover {background:#eff8f4;border-color:#94bcb2}
.shell {max-width:1320px;margin:0 auto;padding:26px 36px 20px}
.hero {min-height:178px;background:#0b4248;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;padding:25px 34px;color:#fff;border-radius:13px 2px 13px 2px;isolation:isolate}
.hero:before {content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(115deg,#10343e 0%,#0c4d50 56%,#12776a 100%)}
.hero:after {content:"";position:absolute;inset:0;z-index:-1;opacity:.15;background-image:linear-gradient(90deg,#a5e6d2 1px,transparent 1px),linear-gradient(#a5e6d2 1px,transparent 1px);background-size:37px 37px;mask-image:linear-gradient(90deg,transparent 35%,#000 100%)}
.hero-copy {max-width:600px;z-index:1}
.hero-label {display:flex;align-items:center;gap:8px;color:#9fdcc9;font-weight:650;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:9px}
.hero-label svg {width:17px;height:17px}
.hero h1 {margin:0;font-size:clamp(25px,3.4vw,39px);font-weight:680;letter-spacing:-1.55px;line-height:1.12}
.hero p {margin:11px 0 0;max-width:500px;font-size:14px;line-height:1.55;color:#ceede5}
.orbit {position:relative;width:238px;height:146px;display:grid;place-items:center;flex:0 0 238px;margin-right:15px}
.ring {position:absolute;width:126px;height:126px;border:1px solid #c6f2df50;border-radius:50%}
.ring.two {width:178px;height:130px;transform:rotate(-23deg)}
.ring.three {width:211px;height:110px;transform:rotate(18deg);border-style:dashed;border-color:#91e5cb75;animation:orbit 28s linear infinite}
@keyframes orbit {to {transform:rotate(378deg)}}
.core {width:71px;height:71px;border-radius:19px 3px 19px 3px;background:linear-gradient(135deg,#c6f2df,#70d6b9);display:grid;place-items:center;box-shadow:0 0 38px #74e8c449;color:#124e4b}
.core svg {width:43px;height:43px;stroke-width:1.65}
.orbit-node {position:absolute;display:grid;place-items:center;width:34px;height:34px;border:1px solid #8ee0c5a0;border-radius:8px;background:#10575b;color:#b9f2de;box-shadow:0 4px 15px #102f3e52;animation:float 5s ease-in-out infinite}
.orbit-node svg {width:19px;height:19px}
.node1 {left:24px;top:22px}.node2 {right:8px;top:58px;animation-delay:.7s}.node3 {left:49px;bottom:5px;animation-delay:1.3s}
@keyframes float {0%,100% {transform:translateY(0)} 50% {transform:translateY(-5px)}}
.work {display:grid;grid-template-columns:minmax(0,1.95fr) minmax(290px,1fr);gap:23px;margin-top:23px;align-items:start}
.panel {background:var(--surface);border:1px solid var(--line);border-radius:9px;box-shadow:0 5px 20px #153f3820;min-width:0}
.panel-head {border-bottom:1px solid var(--line);padding:18px 21px;display:flex;align-items:center;justify-content:space-between;gap:10px}
.panel-title {display:flex;align-items:center;gap:11px}
.panel-title .head-icon {width:36px;height:36px;background:#e4f3ee;color:var(--teal);display:grid;place-items:center;border-radius:6px}
.panel-title h2,.services-head h2 {font-size:17px;letter-spacing:-.45px;margin:0;font-weight:710}
.panel-title p,.services-head p {font-size:12px;color:var(--muted);margin:4px 0 0}
.live {display:flex;align-items:center;gap:7px;color:var(--teal);font-size:11px;font-weight:650;white-space:nowrap}
.live i {width:7px;height:7px;border-radius:50%;background:#27a37c;animation:pulse 2.7s ease-out infinite}
@keyframes pulse {0% {box-shadow:0 0 0 0 #3fbc9680} 70%,100% {box-shadow:0 0 0 7px #3fbc9600}}
.transcript {height:385px;padding:18px 20px;overflow:auto;scrollbar-width:thin;scrollbar-color:#b8cfca transparent;display:flex;flex-direction:column;gap:13px;background:linear-gradient(180deg,#f8fbfa 0%,#fff 55%)}
.entry {display:grid;grid-template-columns:34px minmax(0,1fr);gap:10px;align-items:start;animation:arrive .25s ease-out}
@keyframes arrive {from {opacity:0;transform:translateY(5px)} to {opacity:1;transform:translateY(0)}}
.avatar {height:34px;width:34px;display:grid;place-items:center;border-radius:6px 2px 6px 2px;background:#e0f1eb;color:#086e68}
.avatar svg {width:20px;height:20px}
.entry.visitor .avatar {background:#e4ebee;color:#526875}
.entry-body {border-left:2px solid #8ccbbb;background:#f3f9f6;padding:10px 14px;border-radius:0 5px 5px 0;min-width:0}
.entry.visitor .entry-body {background:#f1f4f6;border-color:#9fb7c2}
.entry-meta {display:flex;justify-content:space-between;gap:8px;align-items:center;font-size:10px;letter-spacing:.6px;color:#456d68;text-transform:uppercase;font-weight:700;margin-bottom:6px}
.entry.visitor .entry-meta {color:#526875}
.entry-time {text-transform:none;letter-spacing:0;font-weight:500;color:#78908f}
.entry-text {margin:0;font-size:14px;line-height:1.62;white-space:pre-wrap;overflow-wrap:anywhere;color:#193641}
.composer {border-top:1px solid var(--line);padding:15px 20px 12px;background:#fff;border-radius:0 0 9px 9px}
.composer label {display:block;font-size:11px;letter-spacing:.4px;font-weight:700;color:#476366;margin-bottom:8px}
.input-row {display:flex;gap:10px;align-items:stretch}
.input-row input {width:100%;min-width:0;flex:1;border:1px solid #cedfdb;padding:13px 14px;color:#163742;outline:none;border-radius:5px;background:#f8faf9}
.input-row input:focus {border-color:#229c86;outline:2px solid #47be9f38}
.send {border:none;background:#0b726b;color:#fff;font-weight:700;padding:0 16px;display:flex;gap:8px;align-items:center;border-radius:5px}
.send svg {width:18px;height:18px}
.send:hover:not(:disabled) {background:#095c57;box-shadow:0 3px 12px #0d756c26}
.hint {font-size:11px;color:var(--muted);margin:8px 0 0;line-height:1.4}
.services {padding:19px}
.services-head {margin-bottom:15px}
.services-grid {display:grid;grid-template-columns:1fr 1fr;gap:10px}
.service {text-align:left;position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:7px;min-height:116px;border:1px solid #dbe7e3;border-radius:6px;background:#f9fcfa;padding:12px;color:#173b45;transition:background .18s,border .18s,transform .18s,box-shadow .18s}
.service:hover:not(:disabled) {transform:translateY(-3px);background:white;border-color:#65b29e;box-shadow:0 6px 15px #147e6f1a}
.service .ico {background:#e2f2e9;color:#137465;width:33px;height:33px;display:grid;place-items:center;border-radius:5px}
.service .ico svg {height:20px;width:20px}
.service b {font-size:13px;line-height:1.15;font-weight:710;letter-spacing:-.13px}
.service small {font-size:11px;color:#657f80;line-height:1.25}
.service .arrow {position:absolute;right:10px;top:13px;color:#88aaa3;width:15px;height:15px}
.privacy {margin-top:13px;background:#f0f5f1;border-left:3px solid #86aa92;padding:12px 11px;display:flex;gap:9px;color:#4b6963;align-items:flex-start}
.privacy svg {width:18px;height:18px;margin-top:1px}
.privacy b {font-size:12px;font-weight:650;display:block;margin-bottom:3px;color:#32554e}
.privacy p {font-size:11px;line-height:1.45;margin:0}
.footer {margin-top:16px;display:flex;justify-content:space-between;gap:12px;color:#66817f;font-size:11px;align-items:center}
.footer b {color:#486b66;font-weight:650}
.typing {display:flex;align-items:center;gap:4px;padding:4px 0}
.typing span {width:6px;height:6px;background:#469681;border-radius:50%;animation:typing 1.1s ease-in-out infinite}
.typing span:nth-child(2) {animation-delay:.15s}.typing span:nth-child(3) {animation-delay:.3s}
@keyframes typing {0%,65%,100% {transform:translateY(0);opacity:.5} 30% {transform:translateY(-3px);opacity:1}}
@media(max-width:900px) {.shell{padding:19px 22px}.top-inner{padding:0 22px}.work{grid-template-columns:minmax(0,1fr);gap:17px}.services-grid{grid-template-columns:repeat(3,1fr)}.transcript{height:355px}}
@media(max-width:570px) {.topbar{height:68px}.top-inner{padding:0 13px}.shell{padding:15px 12px}.top-right{gap:8px}.demo{display:none}.reset{padding:8px 9px;font-size:12px}.brand-name{font-size:21px}.brand-caption{font-size:10px}.brand-symbol{width:36px;height:36px}.hero{padding:21px 19px;min-height:164px}.hero h1{font-size:27px;letter-spacing:-1px}.hero p{font-size:12px}.orbit{display:none}.services-grid{grid-template-columns:1fr 1fr}.panel-head{padding:15px 13px}.panel-title .head-icon{width:30px;height:30px}.panel-title h2{font-size:15px}.live{font-size:10px}.transcript{padding:14px 11px;height:350px}.entry{grid-template-columns:28px minmax(0,1fr);gap:7px}.avatar{width:28px;height:28px}.avatar svg{width:17px;height:17px}.entry-body{padding:9px 10px}.entry-text{font-size:13px}.composer{padding:13px}.send{padding:0 12px}.send svg{width:16px}.footer{display:block;line-height:1.7}.hero-label{font-size:10px}}
@media(prefers-reduced-motion:reduce) {*,*:before,*:after {animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
</head>
<body>
<header class="topbar">
  <div class="top-inner">
    <div class="brand">
      <div class="brand-symbol" aria-hidden="true" data-icon="brand"></div>
      <div><div class="brand-name">Hawi<span>Bot</span></div><div class="brand-caption">Recepção digital inteligente</div></div>
    </div>
    <div class="top-right">
      <div class="demo"><span class="status-dot"></span> Ambiente demonstrativo</div>
      <button class="reset" id="reset" type="button"><span data-icon="reset"></span> Nova sessão</button>
    </div>
  </div>
</header>
<main class="shell">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero-copy">
      <div class="hero-label"><span data-icon="spark"></span> Atendimento virtual</div>
      <h1 id="hero-title">Sua jornada de cuidado<br>começa aqui.</h1>
      <p>Solicite informações sobre consultas, exames e funcionamento da clínica em um só lugar.</p>
    </div>
    <div class="orbit" aria-hidden="true">
      <div class="ring"></div><div class="ring two"></div><div class="ring three"></div>
      <div class="core" data-icon="brand"></div>
      <div class="orbit-node node1" data-icon="calendar"></div>
      <div class="orbit-node node2" data-icon="heart"></div>
      <div class="orbit-node node3" data-icon="file"></div>
    </div>
  </section>
  <div class="work">
    <section class="panel" aria-labelledby="attendance-title">
      <header class="panel-head">
        <div class="panel-title"><span class="head-icon" data-icon="chat"></span><div>
          <h2 id="attendance-title">Atendimento digital</h2><p>Recepção administrativa</p>
        </div></div>
        <span class="live" id="live"><i></i><span id="status">Disponível</span></span>
      </header>
      <div id="transcript" class="transcript" role="log" aria-live="polite" aria-label="Registro da conversa"></div>
      <form class="composer" id="composer">
        <label for="message">SUA SOLICITAÇÃO</label>
        <div class="input-row"><input id="message" placeholder="Ex.: Quero marcar uma consulta" maxlength="500" autocomplete="off" required>
          <button id="send" class="send" type="submit">Enviar <span data-icon="send"></span></button>
        </div>
        <p class="hint">Você também pode utilizar os atalhos de atendimento.</p>
      </form>
    </section>
    <section class="panel services" aria-labelledby="services-title">
      <header class="services-head"><h2 id="services-title">Serviços da clínica</h2><p>Escolha o assunto do atendimento.</p></header>
      <div id="service-grid" class="services-grid"></div>
      <div class="privacy">
        <span data-icon="shield"></span><div><b>Ambiente de demonstração</b><p>Não informe dados pessoais ou médicos. O HawiBot não acessa prontuários nem realiza agendamentos reais.</p></div>
      </div>
    </section>
  </div>
  <footer class="footer"><span><b>HawiBot</b> · Projeto de portfólio de Engenharia de IA</span><span>Python · NLP · TF-IDF · Regressão logística</span></footer>
</main>
<script>
"use strict";
// Ícones funcionais de traço uniforme, sem dependências externas.
const shapes = {
 brand:'<path d="M12 3v18M3 12h18"/><path d="M5 5h4M15 19h4M5 19h4M15 5h4"/>',
 spark:'<path d="M12 2l2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2L12 2z"/><path d="M20 3v4m-2-2h4"/>',
 reset:'<path d="M3 11a9 9 0 1 0 3-6.7L3 7"/><path d="M3 3v4h4"/>',
 calendar:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M8 15h2m4 0h2"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 heart:'<path d="M20 8c0-3-3-5-6-3l-2 2-2-2C7 3 4 5 4 8c0 4 8 9 8 9s8-5 8-9z"/><path d="M5 11h3l2-3 2 6 2-3h5"/>',
 file:'<path d="M8 3h6l5 5v13H5V3z"/><path d="M14 3v6h5M8 13h8M8 17h6"/>',
 chat:'<path d="M4 4h16v12H11l-5 4v-4H4z"/><path d="M8 8h8M8 12h5"/>',
 shield:'<path d="M12 3l8 3v6c0 4-5 8-8 9-3-1-8-5-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/>',
 send:'<path d="M21 3L3 10l8 3 3 8 7-18zM11 13l10-10"/>',
 pin:'<path d="M19 10c0 5-7 10-7 10S5 15 5 10a7 7 0 1 1 14 0z"/><circle cx="12" cy="10" r="2.4"/>',
 cancel:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M9 13l6 5M15 13l-6 5"/>',
 user:'<circle cx="12" cy="8" r="3"/><path d="M5 20v-2a7 7 0 0 1 14 0v2"/>',
 arrow:'<path d="M8 5l7 7-7 7"/>',
 check:'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="m8 12 3 3 5-6"/>'
};
function icon(name) {
 return '<svg viewBox="0 0 24 24" aria-hidden="true">' + shapes[name] + '</svg>';
}
document.querySelectorAll('[data-icon]').forEach(el => el.innerHTML = icon(el.dataset.icon));
const services = [
 ["calendar","Agendar consulta","Novo atendimento","Gostaria de agendar uma consulta"],
 ["check","Meu agendamento","Confirmar uma consulta","Quero verificar meu agendamento"],
 ["file","Resultados de exames","Consultar disponibilidade","Quero consultar meus resultados"],
 ["cancel","Cancelamentos","Orientação administrativa","Como cancelar minha consulta?"],
 ["clock","Horários","Dias de atendimento","Qual é o horário de funcionamento?"],
 ["pin","Localização","Endereço da unidade","Qual é o endereço da clínica?"]
];
const grid = document.getElementById("service-grid");
const transcript = document.getElementById("transcript");
const field = document.getElementById("message");
const sendButton = document.getElementById("send");
const resetButton = document.getElementById("reset");
const status = document.getElementById("status");
let estado = false, busy = false;
services.forEach(([symbol, title, desc, prompt]) => {
 const b = document.createElement("button");
 b.type = "button"; b.className = "service";
 b.innerHTML = '<span class="ico">'+icon(symbol)+'</span><span class="arrow">'+icon("arrow")+'</span><b></b><small></small>';
 b.querySelector("b").textContent=title; b.querySelector("small").textContent=desc;
 b.addEventListener("click", () => { if(!busy) { estado=false; submit(prompt); } });
 grid.appendChild(b);
});
function addEntry(role, message) {
 const section=document.createElement("article"); section.className="entry"+(role==="user"?" visitor":"");
 const avatar=document.createElement("div"); avatar.className="avatar"; avatar.innerHTML=icon(role==="user"?"user":"brand");
 const body=document.createElement("div"); body.className="entry-body";
 const meta=document.createElement("div"); meta.className="entry-meta";
 const author=document.createElement("span"); author.textContent=role==="user"?"Você":"HawiBot · recepção";
 const time=document.createElement("time"); time.className="entry-time"; time.textContent=new Date().toLocaleTimeString("pt-BR",{hour:"2-digit",minute:"2-digit"});
 const text=document.createElement("p"); text.className="entry-text"; text.textContent=message;
 meta.append(author,time); body.append(meta,text); section.append(avatar,body); transcript.appendChild(section);
 transcript.scrollTop=transcript.scrollHeight;
 return {section,body,text};
}
function reset() {
 if(busy) return;
 estado=false; transcript.replaceChildren();
 addEntry("assistant","Olá! Sou o HawiBot. Posso orientar você sobre agendamentos, exames e informações da clínica. Como posso ajudar?");
 status.textContent="Disponível"; field.focus();
}
function setBusy(value) {
 busy=value;
 sendButton.disabled=value; field.disabled=value; resetButton.disabled=value;
 grid.querySelectorAll("button").forEach(b=>b.disabled=value);
 status.textContent=value?"Processando":"Disponível";
}
async function submit(message) {
 message=message.trim().slice(0,500); if(!message||busy)return;
 addEntry("user",message); field.value=""; setBusy(true);
 const loading=addEntry("assistant",""); loading.text.innerHTML='<span class="typing" aria-label="Processando"><span></span><span></span><span></span></span>';
 try {
   const r=await fetch("/api/responder",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({mensagem:message,estado})});
   if(!r.ok) throw Error("Falha de resposta");
   const data=await r.json();
   if(typeof data.resposta!=="string"||typeof data.estado!=="boolean") throw Error("Resposta inválida");
   estado=data.estado; loading.text.textContent=data.resposta;
 } catch(err) { loading.text.textContent="Não foi possível processar a mensagem. Tente novamente."; }
 finally {setBusy(false); transcript.scrollTop=transcript.scrollHeight; field.focus();}
}
document.getElementById("composer").addEventListener("submit",e=>{e.preventDefault();submit(field.value);});
resetButton.addEventListener("click",reset);
reset();
</script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def enviar(self, codigo, corpo, tipo):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; img-src data:; form-action 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(corpo)

    def resposta_json(self, codigo, dados):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.enviar(codigo, corpo, "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/":
            self.enviar(200, HTML.encode("utf-8"), "text/html; charset=utf-8")
        else:
            self.resposta_json(404, {"erro": "Rota não encontrada."})

    def do_POST(self):
        if self.path != "/api/responder":
            self.resposta_json(404, {"erro": "Rota não encontrada."})
            return
        if self.headers.get_content_type() != "application/json":
            self.resposta_json(415, {"erro": "Formato inválido."})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", "0"))
            if not 0 < tamanho <= 8192:
                raise ValueError("Tamanho inválido")
            dados = json.loads(self.rfile.read(tamanho))
            mensagem = dados.get("mensagem")
            estado = dados.get("estado", False)
            if not isinstance(mensagem, str) or not 0 < len(mensagem.strip()) <= 500 or not isinstance(estado, bool):
                raise ValueError("Mensagem ou estado inválido")
        except (ValueError, TypeError, AttributeError, UnicodeError):
            self.resposta_json(400, {"erro": "Solicitação inválida."})
            return
        try:
            resposta, novo_estado = responder(mensagem, estado)
            self.resposta_json(200, {"resposta": str(resposta), "estado": bool(novo_estado)})
        except Exception:
            self.resposta_json(500, {"erro": "Não foi possível processar a mensagem."})


if __name__ == "__main__":
    servidor = ThreadingHTTPServer((HOST, PORT), Handler)
    url = f"http://localhost:{PORT}"
    print(f"HawiBot iniciado em {url}")
    print("Pressione Ctrl+C para encerrar o servidor.")
    try:
        webbrowser.open(url)
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nHawiBot encerrado.")
    finally:
        servidor.server_close()
