/* نَبْر — CPU TTS benchmark report. Vanilla JS, offline, no dependencies. */
(() => {
  'use strict';
  const DATA = window.TTS_BENCHMARK;
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const fmtPct = (v, digits = 1) => (v == null || Number.isNaN(v) ? '—' : `${(v * 100).toFixed(digits)}%`);
  const fmtNum = (v, d = 2) => (v == null || Number.isNaN(v) ? '—' : Number(v).toFixed(d));
  const fmtClock = (s) => {
    if (!isFinite(s) || s < 0) return '0:00';
    const m = Math.floor(s / 60);
    const sec = Math.floor(s % 60);
    return `${m}:${String(sec).padStart(2, '0')}`;
  };
  const fmtDur = (s) => (s == null ? '—' : s >= 60 ? `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}` : `${Number(s).toFixed(1)}s`);
  const pctNoSpace = (v) => fmtPct(v, 1);

  const TONES = ['#e6a15f', '#78dfc0', '#c9b3ff', '#ff8f7e', '#8fb8ff', '#f0d998', '#8fd1ff', '#ffb4d1'];
  const TASK_SHORT = { ar_msa: 'فصحى', ar_tashkeel: 'تشكيل', ar_numbers: 'أرقام', ar_code_switch: 'خلط', ar_long: 'نص طويل', en_core: 'Core', en_numbers: 'Numbers', en_long: 'Long', en_expressive: 'Expressive' };
  const FLAG_LABELS = { no_speech: 'لا كلام مفهوم', high_wer: 'أخطاء عالية', medium_wer: 'أخطاء متوسطة', slower_than_realtime: 'أبطأ من الزمن الحقيقي', clipping: 'تشبّع صوتي' };
  const KIND_LABEL = { standard: 'أساسي', tashkeel: 'تشكيل', numbers: 'أرقام', 'code-switch': 'خلط لغات', long: 'نص طويل', expressive: 'تعبير' };

  function showToast(msg) {
    const t = $('#toast');
    if (!t) return;
    t.textContent = msg;
    t.classList.add('is-show');
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => t.classList.remove('is-show'), 2200);
  }

  if (!DATA || !DATA.models) {
    const main = $('#main');
    if (main) {
      main.insertAdjacentHTML('afterbegin', '<div class="wrap" style="padding-top:88px"><div class="panel" style="padding:28px"><h2>لم يتم العثور على بيانات الاختبار</h2><p style="color:var(--muted)">شغّل <code>python scripts/build_site.py</code> بعد <code>scripts/evaluate.py</code> لتوليد <code>assets/data/benchmark.js</code>.</p></div></div>');
    }
    return;
  }

  const models = DATA.models.map((m, i) => ({ ...m, _index: i, _tone: m.tone || TONES[i % TONES.length] }));
  const modelById = Object.fromEntries(models.map((m) => [m.id, m]));
  const prompts = DATA.prompts;
  const promptById = Object.fromEntries(prompts.map((p) => [p.id, p]));
  const editorial = DATA.editorial || {};
  const ORDER = models.map((m) => m.id);

  // ---------------------------------------------------------------------------
  // Waveform player
  // ---------------------------------------------------------------------------
  const players = new Set();
  let activePlayer = null;

  class WavePlayer {
    constructor(container, opts) {
      this.container = container;
      this.opts = opts;
      this.destroyed = false;
      this.src = opts.src || '';
      this.peaks = Array.isArray(opts.peaks) && opts.peaks.length ? opts.peaks : new Array(64).fill(0.12);
      this.el = document.createElement('div');
      this.el.className = 'player ' + (opts.hero ? 'player-hero' : '') + (opts.sm ? ' player-sm' : '');
      this.el.innerHTML = `
        <button type="button" class="play-btn" aria-label="${esc(opts.label || 'تشغيل العينة الصوتية')}">
          <svg class="ico-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.1v13.8L19.4 12 8 5.1Z" fill="currentColor"/></svg>
          <svg class="ico-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7V5Zm6.4 0H17v14h-3.6V5Z" fill="currentColor"/></svg>
        </button>
        <div class="wave-wrap"><canvas role="slider" tabindex="0" aria-label="شريط التقدم الصوتي" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"></canvas></div>
        <span class="player-time" dir="ltr">0:00 / 0:00</span>`;
      container.replaceChildren(this.el);
      this.btn = $('.play-btn', this.el);
      this.canvas = $('canvas', this.el);
      this.ctx = this.canvas.getContext('2d');
      this.timeEl = $('.player-time', this.el);
      this.audio = new Audio();
      this.audio.preload = 'metadata';
      this.audio.src = this.src;

      this.onBtn = () => {
        if (this.audio.paused) {
          const p = this.audio.play();
          if (p && p.catch) p.catch(() => { this.el.classList.add('is-error'); });
        } else {
          this.audio.pause();
        }
      };
      this.onPlay = () => {
        if (activePlayer && activePlayer !== this) activePlayer.pause();
        activePlayer = this;
        this.el.classList.add('is-playing');
        this.btn.setAttribute('aria-label', 'إيقاف مؤقت');
        this.draw();
      };
      this.onPause = () => {
        this.el.classList.remove('is-playing');
        this.btn.setAttribute('aria-label', this.opts.label || 'تشغيل العينة الصوتية');
        this.draw();
      };
      this.onTime = () => this.update();
      this.onMeta = () => this.update(true);
      this.onEnded = () => { this.audio.currentTime = 0; this.update(true); };
      this.onError = () => {
        this.el.classList.add('is-error');
        this.btn.disabled = true;
        this.timeEl.textContent = '— / —';
        this.draw();
      };
      this.onCanvasClick = (ev) => {
        const dur = this.audio.duration;
        if (!isFinite(dur) || !dur) return;
        const rect = this.canvas.getBoundingClientRect();
        const fracFromLeft = (ev.clientX - rect.left) / rect.width;
        // RTL waveform: time flows from the right edge to the left edge.
        const frac = this.opts.ltr ? fracFromLeft : 1 - fracFromLeft;
        this.audio.currentTime = clamp(frac, 0, 0.995) * dur;
        this.update();
      };
      this.onKey = (ev) => {
        const dur = this.audio.duration;
        if (!isFinite(dur) || !dur) return;
        if (ev.key === 'ArrowLeft') { this.audio.currentTime = clamp((this.audio.currentTime + 5) / dur, 0, 0.995) * dur; ev.preventDefault(); }
        if (ev.key === 'ArrowRight') { this.audio.currentTime = clamp((this.audio.currentTime - 5) / dur, 0, 0.995) * dur; ev.preventDefault(); }
        if (ev.key === ' ' || ev.key === 'Enter') { this.onBtn(); ev.preventDefault(); }
        this.update();
      };
      this.btn.addEventListener('click', this.onBtn);
      this.audio.addEventListener('play', this.onPlay);
      this.audio.addEventListener('pause', this.onPause);
      this.audio.addEventListener('timeupdate', this.onTime);
      this.audio.addEventListener('loadedmetadata', this.onMeta);
      this.audio.addEventListener('durationchange', this.onMeta);
      this.audio.addEventListener('ended', this.onEnded);
      this.audio.addEventListener('error', this.onError);
      this.canvas.addEventListener('click', this.onCanvasClick);
      this.canvas.addEventListener('keydown', this.onKey);

      this.ro = new ResizeObserver(() => this.draw());
      this.ro.observe(this.el);
      players.add(this);
      this.update(true);
      if (!this.src) this.onError();
    }
    get duration() { return isFinite(this.audio.duration) ? this.audio.duration : 0; }
    pause() { try { this.audio.pause(); } catch (_) {} }
    update(forceDraw = false) {
      const cur = this.audio.currentTime || 0;
      const dur = this.duration;
      this.timeEl.textContent = `${fmtClock(cur)} / ${dur ? fmtClock(dur) : '0:00'}`;
      this.canvas.setAttribute('aria-valuenow', String(dur ? Math.round((cur / dur) * 100) : 0));
      this.canvas.setAttribute('aria-valuetext', `${fmtClock(cur)} من ${fmtClock(dur)}`);
      if (forceDraw || !this.el.classList.contains('is-playing')) this.draw();
      else this.draw();
    }
    draw() {
      if (this.destroyed) return;
      const rect = this.canvas.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      const dpr = Math.min(2, window.devicePixelRatio || 1);
      const W = Math.round(rect.width * dpr);
      const H = Math.round(rect.height * dpr);
      if (this.canvas.width !== W || this.canvas.height !== H) { this.canvas.width = W; this.canvas.height = H; }
      const ctx = this.ctx;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, rect.width, rect.height);
      const peaks = this.peaks;
      const n = peaks.length;
      const gap = rect.width < 180 ? 1.3 : 2;
      const bw = Math.max(1, (rect.width - gap * (n - 1)) / n);
      const dur = this.duration;
      const progress = dur ? clamp((this.audio.currentTime || 0) / dur, 0, 1) : 0;
      const accent = this.opts.color || '#e6a15f';
      const base = 'rgba(243,239,229,0.23)';
      const rtl = !this.opts.ltr;
      const radius = Math.min(1.6, bw / 2);
      for (let i = 0; i < n; i++) {
        const v = clamp(peaks[i], 0.03, 1);
        const h = Math.max(2.5, v * (rect.height - 3));
        const y = (rect.height - h) / 2;
        const xNormCenter = (i + 0.5) / n;
        const x = rtl ? rect.width - (i + 1) * bw - i * gap : i * (bw + gap);
        const isPlayed = rtl ? xNormCenter >= 1 - progress : xNormCenter <= progress;
        ctx.fillStyle = isPlayed && progress > 0 ? accent : base;
        ctx.globalAlpha = isPlayed && progress > 0 ? 1 : 0.95;
        if (radius > 0.5 && ctx.roundRect) {
          ctx.beginPath();
          ctx.roundRect(x, y, bw, h, radius);
          ctx.fill();
        } else {
          ctx.fillRect(x, y, bw, h);
        }
      }
      ctx.globalAlpha = 1;
      if (progress > 0 && progress < 1) {
        const px = rtl ? rect.width - progress * rect.width : progress * rect.width;
        ctx.fillStyle = 'rgba(243,239,229,0.55)';
        ctx.fillRect(px - 0.5, 0, 1, rect.height);
      }
    }
    destroy() {
      this.destroyed = true;
      this.pause();
      this.ro && this.ro.disconnect();
      this.btn && this.btn.removeEventListener('click', this.onBtn);
      this.audio && (this.audio.src = '');
      players.delete(this);
      if (activePlayer === this) activePlayer = null;
    }
  }

  function destroyPlayersIn(root) {
    for (const p of Array.from(players)) {
      if (!root || root.contains(p.el)) p.destroy();
    }
  }
  function mountPlayer(container, opts) {
    return new WavePlayer(container, opts);
  }
  function toneOf(model) { return model._tone || '#e6a15f'; }
  function werColor(w) {
    if (w == null) return 'var(--dim)';
    if (w <= 0.1) return 'var(--mint)';
    if (w <= 0.25) return 'var(--sand)';
    return 'var(--rose)';
  }
  function werClass(w) {
    if (w == null) return '';
    if (w <= 0.1) return 'good';
    if (w <= 0.25) return 'mid';
    return 'bad';
  }
  function heatBucket(w) {
    if (w == null) return null;
    if (w <= 0.05) return 0;
    if (w <= 0.15) return 1;
    if (w <= 0.25) return 2;
    if (w <= 0.4) return 3;
    if (w <= 0.6) return 4;
    return 5;
  }
  function modelTask(m, taskId) { return m.tasks && m.tasks[taskId]; }
  function supports(m, taskId) { return !!modelTask(m, taskId); }
  function wers(m) {
    return {
      ar: m.lang_stats && m.lang_stats.ar ? m.lang_stats.ar.wer : null,
      en: m.lang_stats && m.lang_stats.en ? m.lang_stats.en.wer : null,
      all: m.aggregate ? m.aggregate.wer_mean : null,
    };
  }
  function arXrt(m) { return m.lang_stats && m.lang_stats.ar ? m.lang_stats.ar.xrt : null; }
  function enXrt(m) { return m.lang_stats && m.lang_stats.en ? m.lang_stats.en.xrt : null; }
  function sortValue(m, key) {
    const w = wers(m);
    switch (key) {
      case 'rank': return m._index;
      case 'name': return m.name.toLowerCase();
      case 'wer_ar': return w.ar == null ? 99 : w.ar;
      case 'wer_en': return w.en == null ? 99 : w.en;
      case 'wer_all': return w.all == null ? 99 : w.all;
      case 'xrt': return -(m.aggregate?.x_realtime_mean ?? 0);
      case 'ram': return m.run?.peak_rss_mb ?? 99999;
      default: return m._index;
    }
  }

  // ---------------------------------------------------------------------------
  // Hero + ticker
  // ---------------------------------------------------------------------------
  function initHero() {
    const clipRef = editorial.heroClip || { model: ORDER[0], task: 'ar_long' };
    const hm = modelById[clipRef.model] || models[0];
    const clip = hm.tasks[clipRef.task] || Object.values(hm.tasks)[0];
    if (clip) {
      $('#heroPickTitle').textContent = `${hm.name} — ${hm.voice || hm.voice_id}`;
      const badge = $('#heroPickBadge');
      badge.textContent = `WER ${pctNoSpace(clip.wer)} · ${fmtNum(clip.x_realtime, 1)}× RT`;
      mountPlayer($('#heroPlayer'), { src: clip.audio_url, peaks: clip.peaks, hero: true, color: toneOf(hm), label: `تشغيل عيّنة ${hm.name}` });
      const tx = $('#heroTranscript');
      tx.textContent = `«${clip.hypothesis || clip.text}»`;
      tx.setAttribute('dir', 'auto');
    }
    const track = $('#tickerTrack');
    const items = models.map((m) => {
      const w = wers(m);
      const lang = w.ar != null ? 'عربي' : 'إنجليزي';
      const wer = w.ar != null ? w.ar : w.en;
      return `<span class="ticker-item"><i></i><b>${esc(m.name)}</b> · ${lang} WER ${pctNoSpace(wer)} · ${fmtNum(m.aggregate?.x_realtime_mean, 1)}× RT · ${Math.round(m.run?.peak_rss_mb || 0)} MB RAM</span>`;
    }).join('');
    track.innerHTML = items + items;
    const hs = $$('#heroStats dd');
    if (hs.length === 4) {
      hs[0].textContent = String(models.length).padStart(2, '0');
      hs[1].textContent = String(prompts.length).padStart(2, '0');
      hs[2].textContent = String(DATA.scored_clips || 0).padStart(2, '0');
      hs[3].textContent = '00';
    }
    $('#footerBuild').textContent = `DATA · ${DATA.scored_clips || 0} CLIPS · ${DATA.generated_at ? DATA.generated_at.slice(0, 10) : '2026-12-30'}`;
  }

  // ---------------------------------------------------------------------------
  // Picks (verdict)
  // ---------------------------------------------------------------------------
  function initPicks() {
    const root = $('#picksGrid');
    const picks = editorial.picks || [];
    const lead = picks.filter((p) => p.tier === 'lead');
    const side = picks.filter((p) => p.tier !== 'lead');
    const render = (p, idx, isLead) => {
      const m = modelById[p.model] || models[0];
      const clip = p.clip ? modelTask(m, p.clip) : null;
      const stats = [];
      if (clip) stats.push(`<span class="pick-metric">WER <b>${pctNoSpace(clip.wer)}</b></span>`);
      if (clip) stats.push(`<span class="pick-metric">سرعة <b>${fmtNum(clip.x_realtime, 1)}×</b></span>`);
      stats.push(`<span class="pick-metric">ذاكرة <b>${Math.round(m.run?.peak_rss_mb || 0)} MB</b></span>`);
      stats.push(`<span class="pick-metric">ترخيص <b>${esc(m.license)}</b></span>`);
      return `<article class="pick ${isLead ? 'pick-lead' : 'pick-side'}" style="--tone:${toneOf(m)}">
        <div class="pick-top">
          <span class="pick-rank">PICK ${String(idx + 1).padStart(2, '0')}</span>
          <span class="pick-kicker">${esc(p.eyebrow || '')}</span>
        </div>
        <h3>${esc(p.title || m.name)}</h3>
        <p>${p.body || ''}</p>
        <div class="pick-metrics">${stats.join('')}</div>
        <div class="pick-player">
          <div class="pick-player-label"><span>${esc(m.name)} · ${esc(clip ? clip.title_ar : m.voice || '')}</span><span class="mono">${clip ? fmtDur(clip.audio_duration_s) : ''}</span></div>
          <div class="player-slot" data-pick-player="${idx}"></div>
        </div>
      </article>`;
    };
    const leadHtml = lead.map((p, i) => render(p, i, true)).join('');
    const sideHtml = side.map((p, i) => render(p, lead.length + i, false)).join('');
    root.innerHTML = leadHtml + `<div class="picks-side">${sideHtml}</div>`;
    $$('.player-slot[data-pick-player]', root).forEach((slot) => {
      const p = picks[Number(slot.dataset.pickPlayer)];
      const m = modelById[p.model] || models[0];
      const clip = p.clip ? modelTask(m, p.clip) : null;
      if (clip) mountPlayer(slot, { src: clip.audio_url, peaks: clip.peaks, sm: !lead.some((x) => x === p), color: toneOf(m), label: `تشغيل ${m.name}` });
    });
    $('#verdictNote').innerHTML = editorial.verdictNote || '';
  }

  // ---------------------------------------------------------------------------
  // Leaderboard + trade-off map + insights
  // ---------------------------------------------------------------------------
  const lbState = { filter: 'all', sortKey: 'rank', sortDir: 'asc', open: new Set(), sortTouched: false };

  function filteredModels() {
    let list = models.filter((m) => {
      if (lbState.filter === 'all') return true;
      if (lbState.filter === 'ar') return !!m.lang_stats.ar;
      if (lbState.filter === 'en') return !!m.lang_stats.en;
      if (lbState.filter === 'commercial') return !!m.commercial;
      if (lbState.filter === 'cloning') return /^نعم/.test(m.cloning || '');
      return true;
    });
    list = list.slice().sort((a, b) => {
      const va = sortValue(a, lbState.sortKey);
      const vb = sortValue(b, lbState.sortKey);
      if (va < vb) return lbState.sortDir === 'asc' ? -1 : 1;
      if (va > vb) return lbState.sortDir === 'asc' ? 1 : -1;
      return a._index - b._index;
    });
    return list;
  }

  function werCell(w, xrt) {
    if (w == null) return `<span class="cell-na">—</span>`;
    const width = clamp(w / 0.6, 0.03, 1) * 100;
    return `<div class="metric-cell">
      <span class="cell-main" style="color:${werColor(w)}">${pctNoSpace(w)}</span>
      <div class="mini-bar" aria-hidden="true"><i style="width:${width}%;--bar:${werColor(w)}"></i></div>
      ${xrt != null ? `<span class="cell-sub">${fmtNum(xrt, 2)}× RT</span>` : ''}
    </div>`;
  }

  function renderLeaderboard() {
    const list = filteredModels();
    const body = $('#lbBody');
    if (!list.length) {
      body.innerHTML = `<tr><td colspan="9"><div class="cc-empty" style="min-height:160px"><h3>لا توجد نماذج مطابقة</h3><p>جرّب تغيير التصفية.</p></div></td></tr>`;
      $('#lbCount').textContent = '0 نموذج';
      return;
    }
    body.innerHTML = list.map((m, i) => {
      const w = wers(m);
      const xrt = m.aggregate?.x_realtime_mean;
      const rtf = m.aggregate?.rtf_mean;
      const ram = m.run?.peak_rss_mb;
      const licClass = m.commercial ? (String(m.license).includes('OpenRAIL') || String(m.license).includes('AudarAI') ? 'tag-ok' : 'tag-ok') : 'tag-warn';
      const open = lbState.open.has(m.id);
      const detailChips = prompts.filter((p) => m.tasks && m.tasks[p.id]).map((prompt) => {
        const t = m.tasks[prompt.id];
        return `<span class="task-chip" title="${esc(prompt.title_ar)}"><i style="--c:${werColor(t.wer)}"></i>${esc(TASK_SHORT[prompt.id] || prompt.id)} <b>${pctNoSpace(t.wer)}</b></span>`;
      }).join('');
      const firstTask = pidForLang(m, w.ar != null ? 'ar' : 'en');
      const tags = [
        `<span class="tag ${licClass}">${esc(m.license)}</span>`,
        m.commercial ? `<span class="tag">تجاري</span>` : `<span class="tag tag-rose">غير تجاري</span>`,
        /^نعم/.test(m.cloning || '') ? `<span class="tag tag-ok">استنساخ صوت</span>` : '',
      ].filter(Boolean).join(' ');
      return `<tr class="model-row${open ? ' is-open' : ''}" data-id="${m.id}" style="--tone:${toneOf(m)}">
        <td><span class="rank-badge${i === 0 ? ' is-top' : ''}">${String(i + 1).padStart(2, '0')}</span></td>
        <td>
          <div class="model-cell">
            <span class="model-dot" aria-hidden="true"></span>
            <div class="model-name">
              <strong>${esc(m.name)}</strong>
              <small>${esc(m.vendor)} · ${esc(m.params)}</small>
              <span class="model-voice"><bdi>${esc(m.voice || '')}</bdi></span>
            </div>
          </div>
        </td>
        <td>${werCell(w.ar, arXrt(m))}</td>
        <td>${werCell(w.en, enXrt(m))}</td>
        <td>
          <div class="metric-cell">
            <span class="cell-main">${fmtNum(xrt, 2)}<small>× RT</small></span>
            <span class="cell-sub">RTF ${fmtNum(rtf, 2)}</span>
          </div>
        </td>
        <td>
          <div class="metric-cell">
            <span class="cell-main">${ram == null ? '—' : Math.round(ram)}<small>MB</small></span>
            <span class="cell-sub">${esc(m.weights || '')}</span>
          </div>
        </td>
        <td>${werCell(w.all, null)}</td>
        <td><div style="display:flex;flex-direction:column;gap:5px;align-items:flex-start">${tags}</div></td>
        <td class="col-toggle"><button type="button" class="row-toggle" aria-label="تفاصيل ${esc(m.name)}" aria-expanded="${open}"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4.2 6 8.2l4-4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></td>
      </tr>
      <tr class="detail-row${open ? ' is-open' : ''}" data-detail="${m.id}">
        <td colspan="9">
          <div class="detail-inner">
            <div class="detail-block">
              <h4>تفصيل الاختبارات (WER)</h4>
              <div class="task-chip-grid">${detailChips || '<span class="cell-na">—</span>'}</div>
            </div>
            <div class="detail-block">
              <h4>ملاحظات التشغيل</h4>
              <p class="detail-note">${esc(m.source_note || '')}</p>
              <div class="detail-meta">${tags}<span class="tag">${esc(m.runtime || '')}</span></div>
              <button type="button" class="text-link" data-open-lab="${m.id}" data-open-task="${firstTask}" style="border:0;background:none;padding:0">استمع إلى هذا النموذج في المختبر <span aria-hidden="true">←</span></button>
            </div>
          </div>
        </td>
      </tr>`;
    }).join('');
    const labelMap = { wer_ar: 'WER العربي', wer_en: 'WER الإنجليزي', wer_all: 'WER الإجمالي', xrt: 'السرعة', ram: 'الذاكرة', name: 'الاسم', rank: 'الترتيب الموصى به' };
    $('#lbCount').textContent = `${list.length} من ${models.length} نماذج · مرتبة حسب ${labelMap[lbState.sortKey] || ''} ${lbState.sortDir === 'asc' ? '↑' : '↓'}`;
    $$('#lbTable th[data-sort]').forEach((th) => {
      if (th.dataset.sort === lbState.sortKey) th.setAttribute('aria-sort', lbState.sortDir === 'asc' ? 'ascending' : 'descending');
      else th.removeAttribute('aria-sort');
    });
  }

  function pidForLang(m, lang) {
    const pref = lang === 'ar' ? ['ar_msa', 'ar_long', 'ar_tashkeel', 'ar_numbers', 'ar_code_switch'] : ['en_core', 'en_long', 'en_numbers', 'en_expressive'];
    return pref.find((id) => m.tasks && m.tasks[id]) || Object.keys(m.tasks || {})[0];
  }

  function toggleRow(id) {
    if (lbState.open.has(id)) lbState.open.delete(id); else lbState.open.add(id);
    renderLeaderboard();
  }

  function initLeaderboard() {
    // filters
    $$('#lbFilters .seg').forEach((btn) => btn.addEventListener('click', () => {
      $$('#lbFilters .seg').forEach((b) => { b.classList.remove('is-active'); b.setAttribute('aria-pressed', 'false'); });
      btn.classList.add('is-active'); btn.setAttribute('aria-pressed', 'true');
      lbState.filter = btn.dataset.filter;
      if (lbState.filter === 'en' && !lbState.sortTouched) { lbState.sortKey = 'wer_en'; lbState.sortDir = 'asc'; }
      if (lbState.filter !== 'en' && !lbState.sortTouched) { lbState.sortKey = 'rank'; lbState.sortDir = 'asc'; }
      renderLeaderboard();
    }));
    // sorting
    $$('#lbTable th[data-sort]').forEach((th) => th.addEventListener('click', () => {
      const key = th.dataset.sort;
      if (key === 'name' || key === 'rank') { lbState.sortDir = lbState.sortDir === 'asc' ? 'desc' : 'asc'; }
      else if (lbState.sortKey === key) { lbState.sortDir = lbState.sortDir === 'asc' ? 'desc' : 'asc'; }
      else { lbState.sortKey = key; lbState.sortDir = 'asc'; }
      lbState.sortTouched = true;
      renderLeaderboard();
    }));
    $('#lbBody').addEventListener('click', (ev) => {
      const openBtn = ev.target.closest('[data-open-lab]');
      if (openBtn) { ev.stopPropagation(); openLab(openBtn.dataset.openLab, openBtn.dataset.openTask); return; }
      const row = ev.target.closest('tr.model-row');
      if (row) toggleRow(row.dataset.id);
    });
    // insights
    const ig = $('#lbInsights');
    ig.innerHTML = (editorial.insights || []).map((x) => `<article class="insight" style="--tone:${x.tone || 'var(--copper)'}">
      <p class="eyebrow">${esc(x.eyebrow || 'READOUT')}</p>
      <h3>${esc(x.title || '')}</h3>
      <p>${x.body || ''}</p>
    </article>`).join('');
    renderLeaderboard();
    initTradeoff();
  }

  // Trade-off scatter
  const mapState = { lang: 'ar', selected: null };
  function initTradeoff() {
    $$('.seg[data-map-lang]').forEach((btn) => btn.addEventListener('click', () => {
      $$('.seg[data-map-lang]').forEach((b) => { b.classList.remove('is-active'); b.setAttribute('aria-selected', 'false'); });
      btn.classList.add('is-active'); btn.setAttribute('aria-selected', 'true');
      mapState.lang = btn.dataset.mapLang;
      mapState.selected = null;
      renderTradeoff();
    }));
    renderTradeoff();
  }
  function renderTradeoff() {
    const lang = mapState.lang;
    const root = $('#tradeoffChart');
    const pts = models.filter((m) => m.lang_stats && m.lang_stats[lang]).map((m) => ({
      m, x: m.lang_stats[lang].xrt, y: m.lang_stats[lang].wer, r: m.lang_stats[lang].rtf, ram: m.run?.peak_rss_mb || 0,
    }));
    if (!pts.length) { root.innerHTML = '<div class="readout-empty">لا توجد بيانات لهذه اللغة.</div>'; return; }
    const W = 760, H = 392;
    const M = { top: 28, right: 58, bottom: 50, left: 58 };
    const plotW = W - M.left - M.right, plotH = H - M.top - M.bottom;
    const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
    const xMin = Math.max(0, Math.min(...xs) * 0.78), xMax = Math.max(...xs) * 1.12;
    const yMax = Math.max(0.12, Math.max(...ys) * 1.22);
    const sx = (x) => M.left + ((x - xMin) / Math.max(0.001, xMax - xMin)) * plotW;
    const sy = (y) => M.top + (1 - y / yMax) * plotH;
    const radii = pts.map((p) => 9 + 19 * Math.sqrt(Math.min(1, p.ram / 2600)));
    const gridY = 5, gridX = 5;
    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="خريطة الانتشار: معدل أخطاء الكلمات مقابل السرعة">`;
    for (let i = 0; i <= gridY; i++) {
      const val = (yMax / gridY) * i;
      const y = sy(val);
      svg += `<line class="grid-line" x1="${M.left}" y1="${y}" x2="${W - M.right}" y2="${y}"/><text class="axis-text" x="${M.left - 9}" y="${y + 3}" text-anchor="end">${(val * 100).toFixed(0)}%</text>`;
    }
    for (let i = 0; i <= gridX; i++) {
      const val = xMin + ((xMax - xMin) / gridX) * i;
      const x = sx(val);
      svg += `<line class="grid-line" x1="${x}" y1="${M.top}" x2="${x}" y2="${H - M.bottom}"/><text class="axis-text" x="${x}" y="${H - M.bottom + 18}" text-anchor="middle">${val.toFixed(1)}×</text>`;
    }
    svg += `<line class="axis-line" x1="${M.left}" y1="${H - M.bottom}" x2="${W - M.right}" y2="${H - M.bottom}"/><line class="axis-line" x1="${M.left}" y1="${M.top}" x2="${M.left}" y2="${H - M.bottom}"/>`;
    svg += `<text class="axis-title" x="${W - M.right}" y="${H - 10}" text-anchor="end">${lang === 'ar' ? 'السرعة ← أسرع من الزمن الحقيقي' : 'Speed → faster than real time'}</text>`;
    svg += `<text class="axis-title" x="${M.left - 40}" y="${M.top - 10}" text-anchor="start">${lang === 'ar' ? 'WER ↑ أقل = أدق' : 'WER ↑ lower is better'}</text>`;
    // draw bubbles largest first so small ones stay clickable / visible
    const order = pts.map((p, i) => ({ ...p, i, r: radii[i] })).sort((a, b) => b.r - a.r);
    order.forEach((p) => {
      const cx = sx(p.x), cy = sy(p.y), col = toneOf(p.m);
      const labelLeft = cx > W - M.right - 105;
      const lx = labelLeft ? cx - p.r - 8 : cx + p.r + 8;
      const anchor = labelLeft ? 'end' : 'start';
      svg += `<g class="bubble" data-map-model="${p.m.id}" tabindex="0" role="button">
        <circle cx="${cx}" cy="${cy}" r="${p.r}" fill="${col}" fill-opacity="0.24" stroke="${col}" stroke-width="1.7"/>
        <circle cx="${cx}" cy="${cy}" r="3.2" fill="${col}"/>
        <text class="point-label" x="${lx}" y="${cy - 2}" text-anchor="${anchor}">${esc(p.m.name)}</text>
        <text class="point-sub" x="${lx}" y="${cy + 10}" text-anchor="${anchor}">${pctNoSpace(p.y)} · ${fmtNum(p.x, 1)}×</text>
      </g>`;
    });
    svg += `</svg>`;
    root.innerHTML = svg;
    const readout = $('#mapReadout');
    const show = (id) => {
      const p = pts.find((x) => x.m.id === id);
      if (!p) return;
      mapState.selected = id;
      $$('.bubble', root).forEach((b) => b.classList.toggle('is-dim', b.dataset.mapModel !== id));
      const m = p.m;
      const taskId = pidForLang(m, lang);
      const clip = modelTask(m, taskId);
      readout.innerHTML = `<div class="readout-model"><span class="model-dot" style="--tone:${toneOf(m)}"></span>${esc(m.name)}</div>
        <div class="readout-sub">${esc(m.vendor)} · ${esc(m.params)} · ${esc(m.voice || '')}</div>
        <div class="readout-grid">
          <div class="readout-stat"><span>WER ${lang === 'ar' ? 'عربي' : 'إنجليزي'}</span><b>${pctNoSpace(p.y)}</b></div>
          <div class="readout-stat"><span>السرعة</span><b>${fmtNum(p.x, 2)}×</b></div>
          <div class="readout-stat"><span>RTF</span><b>${fmtNum(p.r, 2)}</b></div>
          <div class="readout-stat"><span>ذاكرة الذروة</span><b>${Math.round(p.ram)} MB</b></div>
        </div>
        <button type="button" class="text-link readout-link" data-open-lab="${m.id}" data-open-task="${taskId}" style="border:0;background:none;padding:0">استمع إلى العيّنة <span aria-hidden="true">←</span></button>`;
    };
    const preferredId = lang === 'ar' ? 'phonon_ar_40m' : 'phonon_en_31m';
    const initial = pts.find((p) => p.m.id === preferredId) || pts.slice().sort((a, b) => a.y - b.y)[0];
    show(initial.m.id);
    $$('.bubble', root).forEach((b) => {
      const id = b.dataset.mapModel;
      b.addEventListener('mouseenter', () => show(id));
      b.addEventListener('focus', () => show(id));
      b.addEventListener('click', () => show(id));
      b.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); show(id); } });
    });
    readout.onclick = (ev) => {
      const btn = ev.target.closest('[data-open-lab]');
      if (btn) openLab(btn.dataset.openLab, btn.dataset.openTask);
    };
  }

  // ---------------------------------------------------------------------------
  // Listening lab
  // ---------------------------------------------------------------------------
  const lab = { taskId: null, a: null, b: null, initialized: false };

  function labFixModels(preferredTask) {
    const taskId = preferredTask || lab.taskId || 'ar_msa';
    lab.taskId = taskId;
    const supported = ORDER.filter((id) => supports(modelById[id], taskId));
    if (!supported.length) return;
    if (!lab.a || !supports(modelById[lab.a], taskId)) {
      const wanted = taskId === 'ar_msa' || taskId.startsWith('ar_') ? (supported.includes('phonon_ar_40m') ? 'phonon_ar_40m' : supported[0]) : (supported.includes('phonon_en_31m') ? 'phonon_en_31m' : supported[0]);
      lab.a = wanted;
    }
    if (!lab.b || !supports(modelById[lab.b], taskId) || lab.b === lab.a) {
      const defaultB = taskId.startsWith('ar_') ? ['audar_flash', 'supertonic_3', 'tiny_voca_ar'] : ['supertonic_3', 'audar_flash', 'phonon_en_40m'];
      lab.b = defaultB.find((id) => supported.includes(id) && id !== lab.a) || supported.find((id) => id !== lab.a) || supported[0];
    }
  }

  function renderLab() {
    labFixModels();
    const task = promptById[lab.taskId];
    // tabs
    $('#taskTabs').innerHTML = prompts.map((p, i) => `<button type="button" role="tab" class="task-tab${p.id === lab.taskId ? ' is-active' : ''}" data-task="${p.id}" data-lang="${p.lang}" aria-selected="${p.id === lab.taskId}"><span class="tdot"></span><span class="tnum">${String(i + 1).padStart(2, '0')}</span>${esc(TASK_SHORT[p.id] || p.title_ar)}</button>`).join('');
    // brief
    $$('#taskBrief').length;
    $('#taskBrief').innerHTML = `<div>
        <p class="eyebrow">${task.lang === 'ar' ? 'ARABIC TASK' : 'ENGLISH TASK'} · ${esc(KIND_LABEL[task.kind] || task.kind)}</p>
        <h3>${esc(task.title_ar)}</h3>
        <p class="brief-focus">${esc(task.focus_ar)}</p>
      </div>
      <div>
        <div class="brief-text-label"><span>النص المُدخل إلى النموذج</span><span class="chip chip-dim">${task.accepted_variants > 1 ? `+${task.accepted_variants - 1} قراءة مقبولة` : (task.lang === 'ar' ? 'RTL' : 'LTR')}</span></div>
        <p class="brief-text" dir="${task.lang === 'ar' ? 'rtl' : 'ltr'}" lang="${task.lang}">${esc(task.text)}</p>
      </div>`;
    // selectors
    const supported = ORDER.filter((id) => supports(modelById[id], lab.taskId));
    const optionHtml = supported.map((id) => `<option value="${id}">${esc(modelById[id].name)} — ${esc(modelById[id].voice || '')}</option>`).join('');
    const selA = $('#selectA'), selB = $('#selectB');
    selA.innerHTML = optionHtml; selB.innerHTML = optionHtml;
    selA.value = lab.a; selB.value = lab.b;
    // cards
    renderCompareCard('a', modelById[lab.a], task);
    // allow B empty when only one model supports
    renderCompareCard('b', supported.length > 1 ? modelById[lab.b] : null, task);
    // quick list
    const ql = $('#quickList');
    ql.innerHTML = supported.map((id) => {
      const m = modelById[id]; const t = modelTask(m, id === lab.taskId ? lab.taskId : lab.taskId);
      const cls = id === lab.a ? ' is-a' : id === lab.b ? ' is-b' : '';
      return `<div class="quick-card${cls}" style="--tone:${toneOf(m)}">
        <button type="button" class="quick-main" data-quick-a="${id}">
          <span class="quick-dot"></span>
          <span class="quick-info"><span class="quick-name">${esc(m.name)}</span><span class="quick-meta">WER ${pctNoSpace(t.wer)} · ${fmtNum(t.x_realtime, 2)}× RT · ${Math.round(m.run?.peak_rss_mb || 0)} MB</span></span>
        </button>
        <button type="button" class="quick-b" data-quick-b="${id}" aria-label="ضع ${esc(m.name)} في B" title="ضع في B">B</button>
      </div>`;
    }).join('');
  }

  function renderCompareCard(side, m, task) {
    const root = side === 'a' ? $('#cardA') : $('#cardB');
    destroyPlayersIn(root);
    if (!m) {
      root.innerHTML = `<div class="cc-head"><div class="cc-title"><p class="eyebrow">الصوت B</p><h3>لا يوجد نموذج ثانٍ</h3></div><span class="cc-side" style="background:var(--blue);color:#07101e">B</span></div><div class="cc-empty"><div class="empty-icon">B</div><h3>هذا الاختبار يدعمه نموذج واحد فقط</h3><p>اختر اختبارًا آخر للمقارنة بين نموذجين، أو استمع إلى النموذج المتاح في البطاقة A.</p></div>`;
      return;
    }
    const t = modelTask(m, task.id);
    if (!t) {
      root.innerHTML = `<div class="cc-head"><div class="cc-title"><p class="eyebrow">الصوت ${side.toUpperCase()} · ${esc(m.params)}</p><h3>${esc(m.name)}</h3></div><span class="cc-side" style="background:${side === 'a' ? 'var(--copper)' : 'var(--blue)'};color:#121613">${side.toUpperCase()}</span></div><div class="cc-empty"><div class="empty-icon">—</div><h3>هذا النموذج لا يدعم هذه المهمة</h3><p>${esc(m.source_note || '')}</p></div>`;
      return;
    }
    const flags = (t.flags || []).map((f) => `<span class="chip ${f === 'high_wer' || f === 'no_speech' ? 'chip-rose' : f === 'slower_than_realtime' ? 'chip-copper' : 'chip-dim'}">${esc(FLAG_LABELS[f] || f)}</span>`).join('') || `<span class="chip chip-mint">لا ملاحظات آلية</span>`;
    const f0 = t.f0_median_hz != null ? `${Math.round(t.f0_median_hz)} Hz` : '—';
    root.innerHTML = `<div class="cc-head">
        <div class="cc-title">
          <p class="eyebrow">الصوت ${side.toUpperCase()} · ${esc(m.params)} · ${esc(m.vendor)}</p>
          <h3>${esc(m.name)}</h3>
          <p class="cc-sub"><bdi>${esc(m.voice || '')}</bdi> · <bdi>${esc(m.runtime || '')}</bdi></p>
        </div>
        <span class="cc-side" style="background:${side === 'a' ? 'var(--copper)' : 'var(--blue)'};color:#121613">${side.toUpperCase()}</span>
      </div>
      <div class="cc-audio-wrap">
        <div class="cc-audio-top"><span>${esc(task.title_ar)} · ${fmtDur(t.audio_duration_s)}</span><a href="${t.audio_url}" download>تنزيل WAV</a></div>
        <div class="player-slot" data-card-player="${side}"></div>
      </div>
      <dl class="cc-metrics">
        <div class="cc-metric"><dt>WER</dt><dd class="${werClass(t.wer)}">${pctNoSpace(t.wer)}</dd></div>
        <div class="cc-metric"><dt>CER</dt><dd>${pctNoSpace(t.cer)}</dd></div>
        <div class="cc-metric"><dt>السرعة</dt><dd>${fmtNum(t.x_realtime, 2)}<small>× RT</small></dd></div>
        <div class="cc-metric"><dt>وسيط F0</dt><dd>${t.f0_median_hz != null ? Math.round(t.f0_median_hz) + '<small> Hz</small>' : '—'}</dd></div>
      </dl>
      <div class="cc-flags">${flags}</div>
      <div class="cc-transcripts">
        <div class="tx-block"><div class="tx-label"><span>النص الأصلي</span><span>REFERENCE</span></div><p class="tx-text" dir="${task.lang === 'ar' ? 'rtl' : 'ltr'}" lang="${task.lang}">${esc(task.text)}</p></div>
        <div class="tx-block is-asr"><div class="tx-label"><span>ما سمعه المُقيّم الآلي</span><span>Qwen3-ASR</span></div><p class="tx-text" dir="auto" lang="${task.lang}">${esc(t.hypothesis || 'لم يتعرّف المُقيّم على كلام واضح.')}</p></div>
      </div>
      <p class="cc-op-note">RTF ${fmtNum(t.rtf, 2)} · زمن التوليد ${fmtNum(t.wall_s, 2)} ث · <bdi>${esc(m.license)}</bdi>${m.source_note ? ' — <bdi>' + esc(m.source_note) + '</bdi>' : ''}</p>`;
    const slot = $(`[data-card-player="${side}"]`, root);
    mountPlayer(slot, { src: t.audio_url, peaks: t.peaks, color: side === 'a' ? 'var(--copper)' : 'var(--blue)', label: `تشغيل ${m.name} — ${task.title_ar}` });
  }

  function openLab(modelId, taskId) {
    if (!modelId || !modelById[modelId]) return;
    if (taskId && promptById[taskId]) {
      if (!supports(modelById[modelId], taskId)) {
        const lang = promptById[taskId].lang;
        taskId = pidForLang(modelById[modelId], lang);
      }
      lab.taskId = taskId;
    }
    const oldA = lab.a;
    lab.a = modelId;
    if (lab.b === lab.a) {
      const supported = ORDER.filter((id) => supports(modelById[id], lab.taskId) && id !== lab.a);
      lab.b = supported.find((id) => id === oldA) || supported[0] || lab.b;
    }
    if (!supports(modelById[lab.b], lab.taskId)) {
      const supported = ORDER.filter((id) => supports(modelById[id], lab.taskId) && id !== lab.a);
      lab.b = supported[0] || lab.b;
    }
    renderLab();
    const el = $('#lab');
    if (el) el.scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth', block: 'start' });
    showToast(`المختبر: ${modelById[lab.a].name}`);
  }
  function prefersReducedMotion() { return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches; }

  function initLab() {
    const initialPick = (editorial.picks || [])[0];
    lab.taskId = editorial.labStart?.task || 'ar_msa';
    lab.a = editorial.labStart?.a || initialPick?.model || 'phonon_ar_40m';
    lab.b = editorial.labStart?.b || 'audar_flash';
    if (!promptById[lab.taskId]) lab.taskId = 'ar_msa';
    renderLab();
    $('#taskTabs').addEventListener('click', (ev) => {
      const btn = ev.target.closest('[data-task]');
      if (!btn) return;
      lab.taskId = btn.dataset.task;
      lab.a = null; lab.b = null;
      labFixModels(lab.taskId);
      renderLab();
    });
    $('#selectA').addEventListener('change', (ev) => {
      const val = ev.target.value;
      if (val === lab.b) lab.b = lab.a;
      lab.a = val;
      renderLab();
    });
    $('#selectB').addEventListener('change', (ev) => {
      const val = ev.target.value;
      if (val === lab.a) lab.a = lab.b;
      lab.b = val;
      renderLab();
    });
    $('#swapAB').addEventListener('click', () => {
      const t = lab.a; lab.a = lab.b; lab.b = t;
      renderLab();
    });
    $('#quickList').addEventListener('click', (ev) => {
      const b = ev.target.closest('[data-quick-b]');
      if (b) {
        const id = b.dataset.quickB;
        if (id === lab.a) { showToast('هذا النموذج معروض بالفعل في A'); return; }
        lab.b = id;
        renderLab();
        return;
      }
      const a = ev.target.closest('[data-quick-a]');
      if (a) {
        const id = a.dataset.quickA;
        if (id === lab.b) lab.b = lab.a;
        lab.a = id;
        renderLab();
      }
    });
  }

  // ---------------------------------------------------------------------------
  // Matrix heatmap
  // ---------------------------------------------------------------------------
  function initMatrix() {
    const table = $('#matrixTable');
    const head = `<thead><tr><th class="mx-model-head">النموذج</th>${prompts.map((p) => `<th>${esc(TASK_SHORT[p.id] || p.title_ar)}<span class="mh-lang">${p.lang === 'ar' ? 'AR' : 'EN'} · ${esc(KIND_LABEL[p.kind] || p.kind)}</span></th>`).join('')}</tr></thead>`;
    const rows = models.map((m) => `<tr>
      <td><div class="mx-model"><div class="mx-model-inner"><span class="model-dot" style="--tone:${toneOf(m)}"></span><div><strong>${esc(m.name)}</strong><small>${esc(m.params)} · ${esc(m.vendor)}</small></div></div></div></td>
      ${prompts.map((p) => {
        const t = modelTask(m, p.id);
        if (!t) return `<td><div class="mx-na-cell" title="غير مدعوم">—</div></td>`;
        const b = heatBucket(t.wer);
        return `<td><button type="button" class="mx-btn wer-${b}" data-mx-model="${m.id}" data-mx-task="${p.id}" title="${esc(m.name)} — ${esc(p.title_ar)} · WER ${pctNoSpace(t.wer)} · ${fmtNum(t.x_realtime, 2)}× RT"><span>${pctNoSpace(t.wer)}</span><small>${fmtNum(t.x_realtime, 1)}× RT</small></button></td>`;
      }).join('')}
    </tr>`).join('');
    table.innerHTML = head + `<tbody>${rows}</tbody>`;
    table.addEventListener('click', (ev) => {
      const btn = ev.target.closest('[data-mx-model]');
      if (btn) openLab(btn.dataset.mxModel, btn.dataset.mxTask);
    });
  }

  // ---------------------------------------------------------------------------
  // Voice lab
  // ---------------------------------------------------------------------------
  function initVoices() {
    const voices = (DATA.voices || []).slice().sort((a, b) => (a.f0 == null ? 999 : a.f0) - (b.f0 == null ? 999 : b.f0));
    const chart = $('#voiceChart');
    const maxF0 = 180;
    chart.innerHTML = voices.map((v) => {
      const f0 = v.f0 == null ? 0 : v.f0;
      const w = clamp(f0 / maxF0, 0.04, 1) * 100;
      return `<div class="vc-row">
        <div class="vc-name"><strong>${esc(v.name)}</strong><small>${esc(v.role || '')}</small></div>
        <div class="vc-track"><div class="vc-bar" style="width:${w}%;--tone:${v.tone || 'var(--copper)'}"></div></div>
        <div class="vc-value">${v.f0 == null ? '—' : Math.round(v.f0)} <small>Hz</small></div>
      </div>`;
    }).join('') + `<div class="vc-axis"><span></span><div class="vc-axis-scale"><span>0</span><span>45</span><span>90</span><span>135</span><span>180 Hz</span></div><span></span></div>`;
    const list = $('#voiceList');
    list.innerHTML = voices.map((v, i) => `<div class="voice-row" style="--tone:${v.tone || 'var(--copper)'}">
      <div class="voice-meta">
        <span class="voice-avatar">${esc((v.name || '?').trim().charAt(0))}</span>
        <div><strong>${esc(v.name)}</strong><small>${esc(v.note || '')}</small></div>
      </div>
      <div class="player-slot" data-voice-player="${i}"></div>
      <div class="voice-f0"><b>${v.f0 == null ? '—' : Math.round(v.f0) + ' Hz'}</b><small>وسيط F0</small></div>
    </div>`).join('');
    $$('[data-voice-player]', list).forEach((slot) => {
      const v = voices[Number(slot.dataset.voicePlayer)];
      mountPlayer(slot, { src: v.audio_url, peaks: v.peaks, color: v.tone || 'var(--copper)', label: `تشغيل صوت ${v.name}` });
    });
    const recipe = editorial.voice_recipe || {};
    const rr = $('#voiceRecipe');
    rr.innerHTML = `<p class="eyebrow">${esc(recipe.eyebrow || 'VOICE RECIPE')}</p>
      <h3>${esc(recipe.title || '')}</h3>
      <p class="recipe-intro">${recipe.intro || ''}</p>
      <ol class="recipe-steps">${(recipe.steps || []).map((s) => `<li>${s}</li>`).join('')}</ol>
      <div class="prompt-box">
        <div class="prompt-box-top"><span dir="ltr">VOICE DESIGN PROMPT</span><button type="button" class="copy-btn" id="copyPrompt">نسخ الوصف</button></div>
        <code class="prompt-code" id="promptCode">${esc(recipe.prompt || '')}</code>
      </div>
      <p class="recipe-note">${recipe.note || ''}</p>`;
    const cp = $('#copyPrompt');
    if (cp) cp.addEventListener('click', async () => {
      const text = $('#promptCode').textContent;
      try {
        if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(text);
        else { const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); }
        cp.textContent = 'تم النسخ ✓';
        showToast('تم نسخ وصف الصوت');
        setTimeout(() => { cp.textContent = 'نسخ الوصف'; }, 1800);
      } catch (_) { showToast('تعذّر النسخ — حدّد النص يدويًا'); }
    });
  }

  // ---------------------------------------------------------------------------
  // Method & footer
  // ---------------------------------------------------------------------------
  function initMethod() {
    const mg = $('#methodCards');
    mg.innerHTML = (editorial.method_cards || []).map((c, i) => `<article class="method-card"><p class="eyebrow">${String(i + 1).padStart(2, '0')} · ${esc(c.eyebrow || '')}</p><h3>${esc(c.title || '')}</h3><p>${c.body || ''}</p></article>`).join('');
    const pt = $('#promptTable');
    pt.innerHTML = `<thead><tr><th>#</th><th>الاختبار</th><th>النص المُدخل</th><th>ما يقيسه</th></tr></thead><tbody>${prompts.map((p, i) => `<tr>
      <td class="mono" style="color:var(--dim);font-size:11px">${String(i + 1).padStart(2, '0')}</td>
      <td><span class="pt-id">${esc(p.id)}</span><span class="pt-title">${esc(p.title_ar)}</span><div class="pt-kind"><span class="chip chip-dim">${p.lang === 'ar' ? 'عربي' : 'EN'} · ${esc(KIND_LABEL[p.kind] || p.kind)}${p.accepted_variants > 1 ? ` · +${p.accepted_variants - 1}` : ''}</span></div></td>
      <td><p class="pt-text" dir="${p.lang === 'ar' ? 'rtl' : 'ltr'}" lang="${p.lang}">${esc(p.text)}</p></td>
      <td><p class="pt-focus">${esc(p.focus_ar)}</p></td>
    </tr>`).join('')}</tbody>`;
    const eg = $('#excludedGrid');
    eg.innerHTML = (editorial.excluded || []).map((x) => `<div class="excluded-item"><span class="ex-x" aria-hidden="true">×</span><div><strong>${esc(x.name)}</strong><p>${x.reason || ''}</p></div></div>`).join('');
    const lg = $('#limitsGrid');
    lg.innerHTML = (editorial.limits || []).map((x) => `<div class="limit"><h3><i></i>${esc(x.title)}</h3><p>${x.body || ''}</p></div>`).join('');
  }

  // ---------------------------------------------------------------------------
  // Nav, reveal, mobile menu
  // ---------------------------------------------------------------------------
  function initChrome() {
    const menuBtn = $('#menuBtn'), nav = $('#nav');
    menuBtn.addEventListener('click', () => {
      const open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    $$('#nav a').forEach((a) => a.addEventListener('click', () => { nav.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); }));
    // reveal
    const revealEls = $$('.reveal');
    if ('IntersectionObserver' in window && !prefersReducedMotion()) {
      const ro = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); ro.unobserve(en.target); } });
      }, { threshold: 0.08, rootMargin: '0px 0px -6% 0px' });
      revealEls.forEach((el) => ro.observe(el));
    } else {
      revealEls.forEach((el) => el.classList.add('in'));
    }
    // active nav
    const links = $$('#nav a');
    const map = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
    const sections = Array.from(map.keys()).map((id) => document.getElementById(id)).filter(Boolean);
    if ('IntersectionObserver' in window) {
      const so = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) {
            links.forEach((a) => a.classList.remove('is-active'));
            const a = map.get(en.target.id); if (a) a.classList.add('is-active');
          }
        });
      }, { rootMargin: '-35% 0px -55% 0px', threshold: 0 });
      sections.forEach((s) => so.observe(s));
    }
  }

  // ---------------------------------------------------------------------------
  // Boot
  // ---------------------------------------------------------------------------
  function safe(name, fn) {
    try { fn(); } catch (err) { console.error(`[${name}]`, err); }
  }
  safe('hero', initHero);
  safe('picks', initPicks);
  safe('leaderboard', initLeaderboard);
  safe('lab', initLab);
  safe('matrix', initMatrix);
  safe('voices', initVoices);
  safe('method', initMethod);
  safe('chrome', initChrome);
  // Small test hook (used by the local evidence script to render an audio-error state).
  window.__nabrTest = {
    mountPlayer,
    renderEmptyB: () => renderCompareCard('b', null, promptById[lab.taskId]),
  };
  // Delegated open-lab for dynamic buttons anywhere outside lab/leaderboard
  document.addEventListener('click', (ev) => {
    const btn = ev.target.closest('[data-open-lab]');
    if (btn && !ev.target.closest('#lbBody') && !ev.target.closest('#mapReadout')) openLab(btn.dataset.openLab, btn.dataset.openTask);
  });
})();
