/* =====================================================================
   ESP32 + DSSERVO RDS3218 (20KG) — متحكم سيرفو عبر الواي فاي  v3
   ---------------------------------------------------------------------
   v3: منطق أزرار مبسّط (3 أزرار فقط) + تبديل الاتجاه + مؤشر تقدم
       • ▶ تشغيل        : يذهب للطرف المقابل (حسب الاتجاه)
       • ⏸/▶            : زر واحد يتبدل بين إيقاف مؤقت واستئناف
       • ⏹ إيقاف         : يوقف نهائياً ويثبت في مكانه

   التوصيل: إشارة → D18 | VCC → باور خارجي 6V/3A | GND مشترك
   مكتبة: ESP32Servo
   ===================================================================== */

#include <WiFi.h>
#include <WebServer.h>
#include <DNSServer.h>
#include <ESP32Servo.h>
#include <Preferences.h>
#include <math.h>

/* ==================== إعدادات الشبكة ==================== */
const char* AP_SSID = "Servo-ESP32";
const char* AP_PASS = "12345678";
const uint8_t SERVO_PIN = 18;

/* ==================== الكائنات ==================== */
Servo       servo;
WebServer   server(80);
DNSServer   dnsServer;
Preferences prefs;

/* ==================== الإعدادات ==================== */
struct Config {
  float    startAngle = 10.0f;
  float    endAngle   = 170.0f;
  float    speedDps   = 90.0f;
  uint32_t durationMs = 1500;
  uint8_t  profile    = 0;        // 0 سرعة | 1 مدة
  uint8_t  easing     = 1;
  bool     repeat     = false;
  bool     dir        = false;    // false: start→end | true: end→start
  uint32_t dwellMs    = 500;
  float    maxAngle   = 180.0f;
  uint16_t minUs      = 500;
  uint16_t maxUs      = 2500;
} cfg;

/* ==================== حالة الحركة ==================== */
enum MotionState { IDLE, MOVING, WAITING };
MotionState mstate = IDLE;

float    currentAngle = 0.0f;
float    motionFrom   = 0.0f;
float    motionTo     = 0.0f;
float    resumeTarget = 0.0f;
uint32_t motionStart  = 0;
uint32_t motionLen    = 0;
uint32_t waitStart    = 0;
uint32_t lastTick     = 0;
bool     autoRun      = false;
bool     paused       = false;
bool     wasAuto      = false;

/* ==================== أدوات ==================== */
float clampAngle(float a) {
  if (a < 0.0f)         a = 0.0f;
  if (a > cfg.maxAngle) a = cfg.maxAngle;
  return a;
}

float easeVal(uint8_t e, float t) {
  if (t < 0) t = 0;
  if (t > 1) t = 1;
  switch (e) {
    case 1: return t * t * (3.0f - 2.0f * t);
    case 2: return t * t;
    case 3: return 1.0f - (1.0f - t) * (1.0f - t);
    case 4: return (t < 0.5f) ? 4.0f * t * t * t
                              : 1.0f - powf(-2.0f * t + 2.0f, 3.0f) / 2.0f;
    default: return t;
  }
}

void servoWrite(float angle) {
  angle = clampAngle(angle);
  long us = lroundf(cfg.minUs + (float)(cfg.maxUs - cfg.minUs) * (angle / cfg.maxAngle));
  servo.writeMicroseconds((int)us);
}

void beginMove(float to, bool forceSpeed = false) {
  to = clampAngle(to);
  paused      = false;
  motionFrom  = currentAngle;
  motionTo    = to;
  motionStart = millis();

  float dist = fabsf(to - currentAngle);
  if (cfg.profile == 1 && !forceSpeed) {
    motionLen = cfg.durationMs;
  } else {
    float sp = cfg.speedDps;
    if (sp < 1.0f) sp = 1.0f;
    motionLen = (uint32_t)(dist / sp * 1000.0f);
  }
  if (motionLen < 20) motionLen = 20;
  mstate = MOVING;
}

void stopAll() {
  autoRun = false;
  paused  = false;
  wasAuto = false;
  mstate  = IDLE;
}

void pauseAll() {
  if (paused) return;
  wasAuto      = autoRun;
  resumeTarget = (mstate == MOVING) ? motionTo : currentAngle;
  autoRun      = false;
  mstate       = IDLE;
  paused       = true;
}

void resumeAll() {
  if (!paused) return;
  paused = false;
  if (wasAuto) {
    wasAuto = false;
    startSweep();
  } else if (fabsf(resumeTarget - currentAngle) > 0.3f) {
    beginMove(resumeTarget);
  }
}

void updateMotion() {
  uint32_t now = millis();
  if (now - lastTick < 20) return;
  lastTick = now;

  if (mstate == MOVING) {
    float t = (float)(now - motionStart) / (float)motionLen;
    if (t > 1.0f) t = 1.0f;

    currentAngle = motionFrom + (motionTo - motionFrom) * easeVal(cfg.easing, t);
    servoWrite(currentAngle);

    if (t >= 1.0f) {
      currentAngle = motionTo;
      servoWrite(currentAngle);
      mstate = IDLE;
      if (autoRun && cfg.repeat && fabsf(cfg.endAngle - cfg.startAngle) > 0.5f) {
        waitStart = now;
        mstate    = WAITING;
      }
    }
  }
  else if (mstate == WAITING) {
    if (now - waitStart >= cfg.dwellMs) {
      float target = (fabsf(currentAngle - cfg.startAngle) < fabsf(currentAngle - cfg.endAngle))
                       ? cfg.endAngle : cfg.startAngle;
      beginMove(target);
    }
  }
}

/* ==================== التشغيل ==================== */
float dirTarget() {            // الطرف المقصود حسب الاتجاه المختار
  return cfg.dir ? cfg.startAngle : cfg.endAngle;
}

void startSweep() {
  if (fabsf(cfg.endAngle - cfg.startAngle) < 0.5f) return;
  autoRun = true;
  paused  = false;
  float target = dirTarget();
  if (fabsf(target - currentAngle) < 0.5f)
    target = cfg.dir ? cfg.endAngle : cfg.startAngle;
  beginMove(target);
}

void startMotion() {
  stopAll();                       // تصفير الحالة الحالية
  float span = fabsf(cfg.endAngle - cfg.startAngle);
  if (cfg.repeat && span > 0.5f) {
    startSweep();
    return;
  }
  float target = dirTarget();
  if (fabsf(target - currentAngle) < 0.5f)   // إذا كان بالهدف، اذهب للطرف الثاني
    target = cfg.dir ? cfg.endAngle : cfg.startAngle;
  beginMove(target);
}

/* ==================== التخزين ==================== */
void saveSettings() {
  prefs.begin("servo", false);
  prefs.putFloat ("start", cfg.startAngle);
  prefs.putFloat ("end",   cfg.endAngle);
  prefs.putFloat ("speed", cfg.speedDps);
  prefs.putULong ("dur",   cfg.durationMs);
  prefs.putUChar ("prof",  cfg.profile);
  prefs.putUChar ("ease",  cfg.easing);
  prefs.putBool  ("rep",   cfg.repeat);
  prefs.putBool  ("dir",   cfg.dir);
  prefs.putULong ("dwell", cfg.dwellMs);
  prefs.putFloat ("maxA",  cfg.maxAngle);
  prefs.putUShort("minUs", cfg.minUs);
  prefs.putUShort("maxUs", cfg.maxUs);
  prefs.end();
}

void loadSettings() {
  prefs.begin("servo", true);
  cfg.startAngle = prefs.getFloat ("start", cfg.startAngle);
  cfg.endAngle   = prefs.getFloat ("end",   cfg.endAngle);
  cfg.speedDps   = prefs.getFloat ("speed", cfg.speedDps);
  cfg.durationMs = prefs.getULong ("dur",   cfg.durationMs);
  cfg.profile    = prefs.getUChar ("prof",  cfg.profile);
  cfg.easing     = prefs.getUChar ("ease",  cfg.easing);
  cfg.repeat     = prefs.getBool  ("rep",   cfg.repeat);
  cfg.dir        = prefs.getBool  ("dir",   cfg.dir);
  cfg.dwellMs    = prefs.getULong ("dwell", cfg.dwellMs);
  cfg.maxAngle   = prefs.getFloat ("maxA",  cfg.maxAngle);
  cfg.minUs      = prefs.getUShort("minUs", cfg.minUs);
  cfg.maxUs      = prefs.getUShort("maxUs", cfg.maxUs);
  prefs.end();
  cfg.startAngle = clampAngle(cfg.startAngle);
  cfg.endAngle   = clampAngle(cfg.endAngle);
}

/* ==================== صفحة الويب ==================== */
const char PAGE[] PROGMEM = R"HTML(
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#080a10">
<title>تحكم السيرفو</title>
<style>
:root{
 --bg:#080a10;--card:#12151f;--line:#1e2433;--fg:#e9edf7;--mut:#8992a8;
 --a1:#22d3ee;--a2:#818cf8;--ok:#34d399;--bad:#fb7185;--warn:#fbbf24;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{
 margin:0;color:var(--fg);font-family:system-ui,-apple-system,"Segoe UI",Tahoma,"Noto Sans Arabic",sans-serif;
 background:
  radial-gradient(900px 460px at 8% -12%,#12304466,transparent 62%),
  radial-gradient(820px 460px at 108% 6%,#2a1f5a55,transparent 62%),
  var(--bg);
 -webkit-font-smoothing:antialiased;min-height:100vh;
}
.wrap{max-width:520px;margin:0 auto;padding:16px 14px 34px}
header{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.brand{display:flex;align-items:center;gap:10px}
.logo{width:42px;height:42px;border-radius:13px;display:grid;place-items:center;font-weight:800;
 font-size:17px;color:#06121e;background:linear-gradient(135deg,var(--a1),var(--a2));
 box-shadow:0 8px 22px #22d3ee33}
h1{font-size:15.5px;margin:0;font-weight:700}
.brand p{margin:1px 0 0;font-size:11px;color:var(--mut)}
.status{display:flex;align-items:center;gap:7px;font-size:11.5px;font-weight:700;
 background:#0d1017cc;border:1px solid var(--line);padding:7px 11px;border-radius:99px;
 transition:.2s}
.dot{width:8px;height:8px;border-radius:50%;background:var(--mut);transition:.2s}
.dot.ok{background:var(--ok);animation:pulse 1.6s infinite}
.dot.move{background:var(--a1);animation:pulse 1s infinite}
.dot.pause{background:var(--warn)}
@keyframes pulse{0%{box-shadow:0 0 0 0 #34d39966}80%,100%{box-shadow:0 0 0 7px #34d39900}}

.tabs{display:flex;gap:5px;background:#0d1017;border:1px solid var(--line);
 padding:5px;border-radius:15px;margin-bottom:14px}
.tabs button{flex:1;border:0;background:transparent;color:var(--mut);font:inherit;font-size:13px;
 font-weight:700;padding:10px 4px;border-radius:11px;cursor:pointer;transition:.18s}
.tabs button.active{background:linear-gradient(135deg,#1b2438,#26304a);color:var(--fg);
 box-shadow:0 3px 12px #00000055}

.panel{display:none;animation:fade .22s ease}
.panel.show{display:block}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}

.card{background:linear-gradient(180deg,#141826e6,#111420e6);border:1px solid var(--line);
 border-radius:18px;padding:14px;margin-bottom:12px;box-shadow:0 10px 30px #00000040}
.card h2{font-size:11.5px;color:var(--mut);font-weight:700;letter-spacing:.4px;margin:0 0 8px}

.gauge{position:relative;padding:2px 4px 0}
.gauge svg{width:100%;display:block;overflow:visible}
.gnum{position:absolute;left:0;right:0;bottom:6px;text-align:center;
 font-size:46px;font-weight:800;letter-spacing:-2.5px;font-variant-numeric:tabular-nums;line-height:1}
.gnum em{font-size:20px;font-style:normal;color:var(--mut);margin-inline-start:3px;letter-spacing:0}

.prog{height:6px;background:#0b0d13;border-radius:6px;overflow:hidden;margin:12px 0 10px}
.prog>i{display:block;height:100%;width:0;border-radius:6px;
 background:linear-gradient(90deg,var(--a1),var(--a2));transition:width .15s linear}
.stateline{display:flex;justify-content:space-between;align-items:center;gap:8px;
 font-size:12px;color:var(--mut)}
.stateline b{font-size:12.5px;color:var(--fg);font-weight:700}

.btn{border:1px solid var(--line);background:#161b27;color:var(--fg);border-radius:14px;
 padding:15px 10px;font:inherit;font-size:14px;font-weight:700;display:flex;align-items:center;
 justify-content:center;gap:7px;cursor:pointer;transition:.14s;width:100%;
 -webkit-user-select:none;user-select:none}
.btn:active:not(:disabled){transform:scale(.97);filter:brightness(1.18)}
.btn:disabled{opacity:.32;cursor:not-allowed;filter:grayscale(.35)}
.btn.primary{background:linear-gradient(135deg,var(--a1),var(--a2));border:0;color:#05121f;
 box-shadow:0 10px 26px #4f70ff44;font-weight:800;font-size:15px;padding:18px 10px}
.btn.primary:disabled{box-shadow:none}
.btn.danger{background:#1e1218;border-color:#3d1e28;color:#fda4af}
.btn.ghost{background:#0e121b}
.btn.loading{opacity:.6}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.mt{margin-top:9px}

.lbl{display:flex;justify-content:space-between;align-items:center;font-size:12px;
 color:var(--mut);margin:15px 0 7px;font-weight:600}
.lbl b{color:var(--fg);font-size:12.5px;background:#0d1017;border:1px solid var(--line);
 padding:2px 9px;border-radius:9px;font-variant-numeric:tabular-nums}
input[type=range]{width:100%;height:26px;accent-color:#5b9dff;background:transparent}
input[type=number],select{width:100%;background:#0d1017;border:1px solid var(--line);color:var(--fg);
 border-radius:12px;padding:12px;font:inherit;font-size:15px;outline:none;transition:.15s}
input:focus,select:focus{border-color:#4a6ea8;box-shadow:0 0 0 3px #4a6ea822}

.seg{display:flex;background:#0d1017;border:1px solid var(--line);border-radius:13px;padding:4px;gap:4px}
.seg button{flex:1;border:0;background:transparent;color:var(--mut);padding:10px 4px;border-radius:10px;
 font:inherit;font-size:12.5px;font-weight:700;cursor:pointer;transition:.18s;white-space:nowrap}
.seg button.on{background:#212a3d;color:var(--fg);box-shadow:0 2px 10px #00000055}
.note{font-size:11px;line-height:1.8;color:var(--mut);margin:10px 2px 0}
.hide{display:none!important}
</style>
</head>
<body>
<div class="wrap">

<header>
  <div class="brand">
    <div class="logo">S</div>
    <div><h1>سيرفو RDS3218</h1><p>ESP32 · إشارة D18</p></div>
  </div>
  <div class="status"><span class="dot" id="dot"></span><span id="stxt">…</span></div>
</header>

<nav class="tabs">
  <button class="active" data-tab="0">تحكم</button>
  <button data-tab="1">الحركة</button>
  <button data-tab="2">معايرة</button>
</nav>

<!-- ================= تبويب التحكم ================= -->
<section class="panel show" id="p0">

  <div class="card">
    <div class="gauge">
      <svg viewBox="0 0 200 122">
        <defs>
          <linearGradient id="lg" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stop-color="#22d3ee"/>
            <stop offset="1" stop-color="#818cf8"/>
          </linearGradient>
        </defs>
        <path d="M18 104 A82 82 0 0 1 182 104" fill="none" stroke="#1b2130"
              stroke-width="13" stroke-linecap="round"/>
        <path id="arc" d="M18 104 A82 82 0 0 1 182 104" fill="none" stroke="url(#lg)"
              stroke-width="13" stroke-linecap="round" stroke-dasharray="257.6"
              stroke-dashoffset="257.6"
              style="transition:stroke-dashoffset .18s linear"/>
      </svg>
      <div class="gnum"><span id="cur">--</span><em>°</em></div>
    </div>
    <div class="prog"><i id="progbar"></i></div>
    <div class="stateline"><b id="hint">اضغط تشغيل للبدء</b><span id="mini"></span></div>
  </div>

  <div class="card">
    <h2>التحكم</h2>
    <button id="btnStart" class="btn primary" onclick="cmd('start',this)">▶ تشغيل</button>
    <div class="grid2 mt">
      <button id="btnPause" class="btn" onclick="cmd('pause',this)">⏸ إيقاف مؤقت</button>
      <button id="btnStop" class="btn danger" onclick="cmd('stop',this)">⏹ إيقاف</button>
    </div>
  </div>

  <div class="card">
    <h2>الاتجاه والتكرار</h2>
    <div class="seg" id="dir">
      <button data-v="0" class="on" id="dirA">A ⟶ B</button>
      <button data-v="1" id="dirB">B ⟶ A</button>
    </div>
    <div class="seg mt" id="rep">
      <button data-v="0" class="on">بدون تكرار</button>
      <button data-v="1">ذهاب وعودة</button>
    </div>
    <p class="note">«تشغيل» يذهب للطرف المقابل حسب الاتجاه. لو كان واصل الطرف، يروح للثاني.</p>
  </div>

  <div class="card">
    <h2>حركة يدوية</h2>
    <div class="lbl"><span>الزاوية</span><b id="jogv">90°</b></div>
    <input id="jog" type="range" min="0" max="180" step="1" value="90">
    <div class="grid4 mt">
      <button class="btn ghost" onclick="nudge(-5)">−5°</button>
      <button class="btn ghost" onclick="nudge(-1)">−1°</button>
      <button class="btn ghost" onclick="nudge(1)">+1°</button>
      <button class="btn ghost" onclick="nudge(5)">+5°</button>
    </div>
    <div class="mt"><button class="btn ghost" onclick="jogGo()">اذهب للزاوية</button></div>
  </div>

</section>

<!-- ================= تبويب الحركة ================= -->
<section class="panel" id="p1">
  <div class="card">
    <h2>مدى الحركة</h2>
    <div class="lbl"><span>زاوية A</span><b id="startV">10°</b></div>
    <input id="start" type="range" min="0" max="180" step="1" value="10">
    <div class="lbl"><span>زاوية B</span><b id="endV">170°</b></div>
    <input id="end" type="range" min="0" max="180" step="1" value="170">
  </div>

  <div class="card">
    <h2>طريقة الحركة</h2>
    <div class="seg" id="prof">
      <button data-v="0" class="on">سرعة ثابتة</button>
      <button data-v="1">مدة ثابتة</button>
    </div>

    <div id="boxSpeed">
      <div class="lbl"><span>السرعة</span><b id="speedV">90 °/ث</b></div>
      <input id="speed" type="range" min="1" max="360" step="1" value="90">
    </div>

    <div id="boxDur" class="hide">
      <div class="lbl"><span>المدة</span><b id="durV">1500 ms</b></div>
      <input id="dur" type="range" min="100" max="10000" step="50" value="1500">
    </div>

    <div class="lbl"><span>منحنى الحركة</span></div>
    <select id="easing">
      <option value="0">خطي — سرعة واحدة</option>
      <option value="1">ناعم S-Curve</option>
      <option value="2">تسارع تدريجي</option>
      <option value="3">تباطؤ تدريجي</option>
      <option value="4">تسارع ثم تباطؤ</option>
    </select>

    <div id="boxDwell">
      <div class="lbl"><span>توقف بين الحركتين</span><b id="dwellV">500 ms</b></div>
      <input id="dwell" type="range" min="0" max="5000" step="50" value="500">
    </div>

    <div class="mt"><button class="btn primary" onclick="save()">💾 حفظ الإعدادات</button></div>
  </div>
</section>

<!-- ================= تبويب المعايرة ================= -->
<section class="panel" id="p2">
  <div class="card">
    <h2>المعايرة</h2>
    <div class="lbl"><span>أقصى زاوية</span><b id="maxAngleV">180°</b></div>
    <input id="maxAngle" type="range" min="90" max="270" step="1" value="180">

    <div class="lbl"><span>أدنى نبضة (µs)</span><b id="minUsV">500</b></div>
    <input id="minUs" type="range" min="300" max="900" step="10" value="500">

    <div class="lbl"><span>أقصى نبضة (µs)</span><b id="maxUsV">2500</b></div>
    <input id="maxUs" type="range" min="2100" max="2900" step="10" value="2500">

    <p class="note">لو السيرفو يطنّ عند الطرف، قرّب النبضات للداخل (600 / 2400).</p>
    <div class="mt"><button class="btn primary" onclick="save()">💾 حفظ المعايرة</button></div>
  </div>
</section>

</div>

<script>
const $=id=>document.getElementById(id);
const ARC=257.6;
let maxA=180, prof=0, rep=0, dir=0, dragging=false, busy=false;
let curState='IDLE', curProg=0;

/* ---------- تبويبات ---------- */
document.querySelectorAll('.tabs button').forEach(b=>{
  b.onclick=()=>{
    document.querySelectorAll('.tabs button').forEach(x=>x.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(x=>x.classList.remove('show'));
    b.classList.add('active'); $('p'+b.dataset.tab).classList.add('show');
  };
});

/* ---------- Segmented ---------- */
function setSeg(id,v){ document.querySelectorAll('#'+id+' button')
  .forEach(b=>b.classList.toggle('on', b.dataset.v===String(v))); }

document.querySelectorAll('#prof button').forEach(b=>b.onclick=()=>{
  prof=+b.dataset.v; setSeg('prof',prof); applyProf(); schedule();
});
document.querySelectorAll('#rep button').forEach(b=>b.onclick=()=>{
  rep=+b.dataset.v; setSeg('rep',rep); schedule(); fetch('/api/save');
});
document.querySelectorAll('#dir button').forEach(b=>b.onclick=()=>{
  dir=+b.dataset.v; setSeg('dir',dir); schedule(); fetch('/api/save');
});
function applyProf(){
  $('boxSpeed').classList.toggle('hide', prof!==0);
  $('boxDur').classList.toggle('hide', prof!==1);
  $('boxDwell').classList.toggle('hide', rep===0);
}

/* ---------- إعدادات ---------- */
function payload(){
  return new URLSearchParams({
    start:$('start').value, end:$('end').value, speed:$('speed').value,
    dur:$('dur').value, profile:prof, easing:$('easing').value, repeat:rep,
    dir:dir, dwell:$('dwell').value, maxAngle:$('maxAngle').value,
    minUs:$('minUs').value, maxUs:$('maxUs').value
  });
}
let t=null;
function schedule(){ clearTimeout(t); t=setTimeout(()=>fetch('/api/set?'+payload()).then(poll),260); }

function bindRange(id,label,fmt){
  const el=$(id), lb=$(label);
  el.addEventListener('input',()=>{ lb.textContent=fmt(el.value); schedule(); });
}
bindRange('start','startV',v=>v+'°');
bindRange('end','endV',v=>v+'°');
bindRange('speed','speedV',v=>v+' °/ث');
bindRange('dur','durV',v=>v+' ms');
bindRange('dwell','dwellV',v=>v+' ms');
bindRange('maxAngle','maxAngleV',v=>v+'°');
bindRange('minUs','minUsV',v=>v+'');
bindRange('maxUs','maxUsV',v=>v+'');
$('easing').addEventListener('change',schedule);

/* ---------- حركة يدوية ---------- */
const jog=$('jog');
jog.addEventListener('input',()=>{ dragging=true; $('jogv').textContent=jog.value+'°'; });
jog.addEventListener('change',()=>{ dragging=false; jogGo(); });
function jogGo(){ fetch('/api/jog?angle='+jog.value).then(poll); }
function nudge(d){ fetch('/api/nudge?d='+d).then(poll); }
function save(){ fetch('/api/set?'+payload()).then(()=>fetch('/api/save')).then(poll); }

/* ---------- أوامر مع تغذية راجعة ---------- */
async function cmd(c,el){
  if(busy) return;
  busy=true;
  el.classList.add('loading');
  navigator.vibrate && navigator.vibrate(12);
  try{ await fetch('/api/'+c,{cache:'no-store'}); }catch(e){}
  await poll();
  el.classList.remove('loading');
  busy=false;
}

/* ---------- واجهة الحالة ---------- */
function applyUI(){
  const moving = curState==='MOVE';
  const running= curState==='RUN' || curState==='WAIT';
  const isPaused = curState==='PAUSE';

  $('btnStart').disabled = moving || running || isPaused;
  $('btnPause').disabled = !(moving || running || isPaused);
  $('btnStop').disabled  = !(moving || running || isPaused);
  $('btnPause').textContent = isPaused ? '▶ استئناف' : '⏸ إيقاف مؤقت';

  let hint='', mini='', cls='', st='';
  if(isPaused){ st='موقوف مؤقتاً'; cls='pause'; hint='اضغط استئناف لإكمال الحركة'; }
  else if(moving){ st='يتحرك'; cls='move'; hint='جاري الانتقال…'; }
  else if(running){ st='تكرار'; cls='ok'; hint='ذهاب وعودة مستمر'; }
  else if(curState==='WAIT'){ st='انتظار'; cls='ok'; hint='انتظار قبل الحركة التالية'; }
  else { st='جاهز'; cls=''; hint = rep ? 'اضغط تشغيل لبدء الذهاب والعودة' : 'اضغط تشغيل للانتقال'; }

  $('stxt').textContent = st;
  $('dot').className = 'dot '+cls;
  $('hint').textContent = hint;
  $('mini').textContent = (dir? 'B ⟶ A' : 'A ⟶ B') + (rep ? ' · تكرار' : '');
}

/* ---------- تحديث الحالة ---------- */
function syncRange(id,label,v,fmt){
  const el=$(id);
  if(document.activeElement!==el){ el.value=v; $(label).textContent=fmt(v); }
}

async function poll(){
  try{
    const s=await (await fetch('/api/state',{cache:'no-store'})).json();
    maxA=s.maxAngle; curState=s.state; curProg=s.prog;

    const a=Math.max(0,Math.min(s.a,maxA));
    $('cur').textContent=a.toFixed(1);
    $('arc').setAttribute('stroke-dashoffset', (ARC*(1-a/maxA)).toFixed(2));
    $('progbar').style.width = (s.state==='MOVE' ? (s.prog*100).toFixed(1) : 0)+'%';

    if(!dragging){
      jog.max=maxA; jog.value=a; $('jogv').textContent=a.toFixed(0)+'°';
    }

    syncRange('start','startV',s.start,v=>v+'°');
    syncRange('end','endV',s.end,v=>v+'°');
    syncRange('speed','speedV',s.speed,v=>v+' °/ث');
    syncRange('dur','durV',s.dur,v=>v+' ms');
    syncRange('dwell','dwellV',s.dwell,v=>v+' ms');
    syncRange('maxAngle','maxAngleV',s.maxAngle,v=>v+'°');
    syncRange('minUs','minUsV',s.minUs,v=>v+'');
    syncRange('maxUs','maxUsV',s.maxUs,v=>v+'');
    if(document.activeElement!==$('easing')) $('easing').value=s.easing;

    if(prof!==s.profile){ prof=s.profile; setSeg('prof',prof); applyProf(); }
    if(rep!==s.repeat){ rep=s.repeat; setSeg('rep',rep); applyProf(); }
    if(dir!==s.dir){ dir=s.dir; setSeg('dir',dir); }

    /* تسميات الاتجاه بقيم الزوايا الحقيقية */
    $('dirA').textContent = s.start.toFixed(0)+'° ⟶ '+s.end.toFixed(0)+'°';
    $('dirB').textContent = s.end.toFixed(0)+'° ⟶ '+s.start.toFixed(0)+'°';

    $('start').max=maxA; $('end').max=maxA;
    applyUI();
  }catch(e){
    $('stxt').textContent='انقطاع'; $('dot').className='dot';
  }
}
setInterval(poll,350); poll();
</script>
</body>
</html>
)HTML";

/* ==================== معالجات API ==================== */
void ok() { server.send(200, "application/json", "{\"ok\":1}"); }

void handleRoot() { server.send_P(200, "text/html; charset=utf-8", PAGE); }

void handleState() {
  const char* st = paused ? "PAUSE"
                 : autoRun ? "RUN"
                 : (mstate == MOVING ? "MOVE" : (mstate == WAITING ? "WAIT" : "IDLE"));

  float prog = 1.0f;
  if (mstate == MOVING)        prog = (float)(millis() - motionStart) / (float)motionLen;
  else if (mstate == WAITING)  prog = 0.0f;
  if (prog < 0) prog = 0;
  if (prog > 1) prog = 1;

  char json[480];
  snprintf(json, sizeof(json),
    "{\"a\":%.1f,\"state\":\"%s\",\"prog\":%.3f,\"start\":%.1f,\"end\":%.1f,"
    "\"speed\":%.1f,\"dur\":%lu,\"profile\":%u,\"easing\":%u,\"repeat\":%u,\"dir\":%u,"
    "\"dwell\":%lu,\"maxAngle\":%.0f,\"minUs\":%u,\"maxUs\":%u}",
    currentAngle, st, prog, cfg.startAngle, cfg.endAngle, cfg.speedDps,
    (unsigned long)cfg.durationMs, cfg.profile, cfg.easing,
    cfg.repeat ? 1 : 0, cfg.dir ? 1 : 0, (unsigned long)cfg.dwellMs,
    cfg.maxAngle, cfg.minUs, cfg.maxUs);
  server.send(200, "application/json", json);
}

void handleSet() {
  if (server.hasArg("start"))   cfg.startAngle = clampAngle(server.arg("start").toFloat());
  if (server.hasArg("end"))     cfg.endAngle   = clampAngle(server.arg("end").toFloat());
  if (server.hasArg("speed"))   cfg.speedDps   = max(1.0f, server.arg("speed").toFloat());
  if (server.hasArg("dur"))     cfg.durationMs = (uint32_t)max(20L, server.arg("dur").toInt());
  if (server.hasArg("profile")) cfg.profile    = (uint8_t)constrain(server.arg("profile").toInt(), 0, 1);
  if (server.hasArg("easing"))  cfg.easing     = (uint8_t)constrain(server.arg("easing").toInt(), 0, 4);
  if (server.hasArg("repeat"))  cfg.repeat     = server.arg("repeat").toInt() != 0;
  if (server.hasArg("dir"))     cfg.dir        = server.arg("dir").toInt() != 0;
  if (server.hasArg("dwell"))   cfg.dwellMs    = (uint32_t)max(0L, server.arg("dwell").toInt());

  bool reattach = false;
  if (server.hasArg("maxAngle")) {
    float m = constrain(server.arg("maxAngle").toFloat(), 90.0f, 270.0f);
    if (m != cfg.maxAngle) { cfg.maxAngle = m; reattach = true; }
  }
  if (server.hasArg("minUs")) {
    uint16_t v = (uint16_t)constrain(server.arg("minUs").toInt(), 200, 1500);
    if (v != cfg.minUs) { cfg.minUs = v; reattach = true; }
  }
  if (server.hasArg("maxUs")) {
    uint16_t v = (uint16_t)constrain(server.arg("maxUs").toInt(), 1500, 3000);
    if (v != cfg.maxUs) { cfg.maxUs = v; reattach = true; }
  }

  if (reattach) {
    servo.detach();
    delay(10);
    servo.attach(SERVO_PIN, cfg.minUs, cfg.maxUs);
    servoWrite(currentAngle);
  }
  ok();
}

/* ==================== Setup / Loop ==================== */
void setup() {
  Serial.begin(115200);
  loadSettings();

  servo.setPeriodHertz(50);
  servo.attach(SERVO_PIN, cfg.minUs, cfg.maxUs);
  currentAngle = cfg.startAngle;
  servoWrite(currentAngle);

  WiFi.mode(WIFI_AP);
  WiFi.softAP(AP_SSID, AP_PASS);
  delay(200);
  dnsServer.start(53, "*", WiFi.softAPIP());

  server.on("/", HTTP_GET, handleRoot);
  server.on("/api/state", HTTP_GET, handleState);
  server.on("/api/set",   HTTP_GET, handleSet);

  server.on("/api/start",  HTTP_GET, []() { startMotion(); ok(); });
  server.on("/api/stop",   HTTP_GET, []() { stopAll();            ok(); });
  server.on("/api/pause",  HTTP_GET, []() { paused ? resumeAll() : pauseAll(); ok(); });
  server.on("/api/resume", HTTP_GET, []() { resumeAll();          ok(); });
  server.on("/api/jog",    HTTP_GET, []() {
    float a = server.hasArg("angle") ? server.arg("angle").toFloat() : currentAngle;
    stopAll(); beginMove(a, true); ok();
  });
  server.on("/api/nudge", HTTP_GET, []() {
    float d = server.hasArg("d") ? server.arg("d").toFloat() : 5.0f;
    stopAll(); beginMove(currentAngle + d, true); ok();
  });
  server.on("/api/save", HTTP_GET, []() { saveSettings(); ok(); });

  server.onNotFound([]() {
    String url = "http://" + WiFi.softAPIP().toString() + "/";
    server.sendHeader("Location", url, true);
    server.send(302, "text/plain", "");
  });

  server.begin();

  Serial.println("\n=== Servo Controller v3 Ready ===");
  Serial.print("WiFi: ");     Serial.println(AP_SSID);
  Serial.print("Password: "); Serial.println(AP_PASS);
  Serial.print("Open: http://"); Serial.println(WiFi.softAPIP());
}

void loop() {
  dnsServer.processNextRequest();
  server.handleClient();
  updateMotion();
}
