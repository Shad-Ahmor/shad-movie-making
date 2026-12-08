import fs from 'fs';
import path from 'path';
import http from 'http';
import { execFileSync, spawn } from 'child_process';

['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy'].forEach(k => delete process.env[k]);

function parseArgs(argv) {
  const opts = {
    text: '',
    textFile: '',
    gender: 'female',
    scene: 'Storytelling',
    out: path.join(process.env.HOME || '/tmp', 'Downloads', `sarvam_tts_${Date.now()}.mp3`),
    port: '9333',
    skipClear: false,
    openOnly: false,
  };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--text' && argv[i + 1]) opts.text = argv[++i];
    else if (a === '--text-file' && argv[i + 1]) opts.textFile = argv[++i];
    else if (a === '--gender' && argv[i + 1]) opts.gender = argv[++i].toLowerCase();
    else if (a === '--scene' && argv[i + 1]) opts.scene = argv[++i];
    else if (a === '--out' && argv[i + 1]) opts.out = argv[++i];
    else if (a === '--port' && argv[i + 1]) opts.port = argv[++i];
    else if (a === '--skip-clear') opts.skipClear = true;
    else if (a === '--open-only') opts.openOnly = true;
  }
  if (opts.textFile && fs.existsSync(opts.textFile)) {
    opts.text = fs.readFileSync(opts.textFile, 'utf8').trim();
  }
  if (!opts.openOnly && !opts.text) {
    console.error('Error: --text or --text-file is required (unless --open-only is used).');
    process.exit(1);
  }
  return opts;
}

const SCENE_VOICES = {
  'Voice agent': { female: 'Aparna', male: 'Shubh' },
  'Collections': { female: 'Aparna', male: 'Shubh' },
  'Healthcare':  { female: 'Ishita', male: 'Shubh' },
  'Telephony':   { female: 'Aparna', male: 'Shubh' },
  'Storytelling':{ female: 'Roopa',  male: 'Anand' },
};

function chunkText(text, maxLen = 1800) {
  if (text.length <= maxLen) return [text];
  const sentences = text.split(/(?<=[।.!?])\s+/);
  const chunks = [];
  let cur = '';
  for (const s of sentences) {
    if ((cur + ' ' + s).trim().length > maxLen) {
      if (cur.trim()) chunks.push(cur.trim());
      cur = s;
    } else {
      cur = (cur + ' ' + s).trim();
    }
  }
  if (cur.trim()) chunks.push(cur.trim());
  return chunks;
}

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

function httpGetJson(url) {
  return new Promise((resolve, reject) => {
    const req = http.get(url, (res) => {
      let data = '';
      res.on('data', c => data += c);
      res.on('end', () => {
        try { resolve(JSON.parse(data)); } catch (e) { reject(e); }
      });
    });
    req.on('error', reject);
    req.setTimeout(2500, () => { req.destroy(new Error('timeout')); });
  });
}

class CDPClient {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.nextId = 1;
    this.pending = new Map();
    this.listeners = new Map();
    this.ready = new Promise((resolve, reject) => {
      this.ws.onopen = () => resolve();
      this.ws.onerror = (e) => reject(new Error(e?.message || 'WebSocket error'));
    });
    this.ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(`CDP ${msg.error.message || JSON.stringify(msg.error)}`));
        else resolve(msg.result || {});
      } else if (msg.method) {
        const cbs = this.listeners.get(msg.method) || [];
        for (const cb of cbs) cb(msg.params || {}, msg.sessionId);
      }
    };
  }
  async connect() { await this.ready; return this; }
  on(method, cb) {
    if (!this.listeners.has(method)) this.listeners.set(method, []);
    this.listeners.get(method).push(cb);
  }
  off(method, cb) {
    const arr = this.listeners.get(method);
    if (arr) this.listeners.set(method, arr.filter(x => x !== cb));
  }
  send(method, params = {}, sessionId = undefined) {
    return new Promise((resolve, reject) => {
      const id = this.nextId++;
      this.pending.set(id, { resolve, reject });
      const payload = sessionId ? { id, method, params, sessionId } : { id, method, params };
      this.ws.send(JSON.stringify(payload));
    });
  }
  async eval(expression, awaitPromise = true) {
    const res = await this.send('Runtime.evaluate', {
      expression,
      awaitPromise,
      returnByValue: true,
    });
    if (res?.exceptionDetails) {
      throw new Error(res.exceptionDetails.text || res.exceptionDetails.exception?.description || 'Runtime.evaluate error');
    }
    return res?.result?.value;
  }
  close() { try { this.ws.close(); } catch {} }
}

async function ensureNormalChrome(port) {
  const base = `http://127.0.0.1:${port}`;
  try {
    const ver = await httpGetJson(`${base}/json/version`);
    if (ver?.webSocketDebuggerUrl) {
      console.log(`Reusing already-open normal Chrome on port ${port}.`);
      return ver.webSocketDebuggerUrl;
    }
  } catch {}

  const profileDir = path.join(process.env.HOME || '/tmp', '.sarvam_chrome_profile');
  fs.mkdirSync(profileDir, { recursive: true });
  const child = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${profileDir}`,
    '--incognito',
    '--auto-open-devtools-for-tabs',
    '--no-first-run',
    '--no-default-browser-check',
  ], { detached: true, stdio: 'ignore' });
  child.unref();

  for (let i = 0; i < 25; i++) {
    await sleep(400);
    try {
      const ver = await httpGetJson(`${base}/json/version`);
      if (ver?.webSocketDebuggerUrl) {
        console.log(`Opened normal Chrome (no automation flags) on port ${port}.`);
        return ver.webSocketDebuggerUrl;
      }
    } catch {}
  }
  throw new Error(`Could not connect to normal Chrome on ${base}`);
}

async function openDevToolsApplicationTab(browserCdp) {
  let dt = null;
  for (let i = 0; i < 15; i++) {
    const { targetInfos } = await browserCdp.send('Target.getTargets');
    dt = targetInfos.find(t => t.url && t.url.startsWith('devtools://'));
    if (dt) break;
    await sleep(300);
  }
  if (!dt) {
    try {
      execFileSync('osascript', [
        '-e', 'tell application "Google Chrome" to activate',
        '-e', 'tell application "System Events" to keystroke "i" using {command down, option down}',
      ], { stdio: 'ignore' });
      for (let i = 0; i < 15; i++) {
        const { targetInfos } = await browserCdp.send('Target.getTargets');
        dt = targetInfos.find(t => t.url && t.url.startsWith('devtools://'));
        if (dt) break;
        await sleep(300);
      }
    } catch {}
  }
  if (!dt) {
    console.warn('Warning: DevTools target not found; continuing.');
    return false;
  }

  const { sessionId } = await browserCdp.send('Target.attachToTarget', { targetId: dt.targetId, flatten: true });
  await browserCdp.send('Runtime.evaluate', {
    expression: `window.DevToolsAPI?.showPanel?.('resources')`,
    returnByValue: true,
  }, sessionId);
  await sleep(400);
  const check = await browserCdp.send('Runtime.evaluate', {
    expression: `(() => {
      function findAll(root, pred, out = []) {
        for (const el of root.querySelectorAll('*')) {
          if (pred(el)) out.push(el);
          if (el.shadowRoot) findAll(el.shadowRoot, pred, out);
        }
        return out;
      }
      return findAll(document, el => el.id === 'tab-resources' && el.getAttribute?.('aria-selected') === 'true').length > 0;
    })()`,
    returnByValue: true,
  }, sessionId);
  await browserCdp.send('Target.detachFromTarget', { sessionId }).catch(() => {});
  const ok = Boolean(check?.result?.value);
  console.log(`Chrome DevTools Application tab selected: ${ok}`);
  return ok;
}

async function clearBrowserCacheAndSiteData(pageCdp) {
  await pageCdp.send('Network.clearBrowserCache').catch(() => {});
  await pageCdp.send('Network.clearBrowserCookies').catch(() => {});
  for (const origin of ['https://www.sarvam.ai', 'https://sarvam.ai']) {
    await pageCdp.send('Storage.clearDataForOrigin', { origin, storageTypes: 'all' }).catch(() => {});
  }
  await pageCdp.eval(`(async () => {
    try { localStorage.clear(); } catch {}
    try { sessionStorage.clear(); } catch {}
    try {
      if ('caches' in window) {
        const keys = await caches.keys();
        await Promise.all(keys.map(k => caches.delete(k)));
      }
    } catch {}
    try {
      if ('serviceWorker' in navigator) {
        const regs = await navigator.serviceWorker.getRegistrations();
        await Promise.all(regs.map(r => r.unregister()));
      }
    } catch {}
  })()`);
  console.log('Cleared all browser cache, cookies, and site storage for sarvam.ai.');
}

async function clearAllIndexedDB(pageCdp) {
  let cdpDeleted = 0;
  await pageCdp.send('IndexedDB.enable').catch(() => {});
  for (const origin of ['https://www.sarvam.ai', 'https://sarvam.ai']) {
    try {
      const { databaseNames } = await pageCdp.send('IndexedDB.requestDatabaseNames', { securityOrigin: origin });
      for (const dbName of (databaseNames || [])) {
        await pageCdp.send('IndexedDB.deleteDatabase', { securityOrigin: origin, databaseName: dbName });
        cdpDeleted++;
      }
    } catch {}
    await pageCdp.send('Storage.clearDataForOrigin', { origin, storageTypes: 'indexeddb' }).catch(() => {});
  }
  const pageDeleted = await pageCdp.eval(`(async () => {
    if (!window.indexedDB?.databases) return 0;
    const dbs = await window.indexedDB.databases();
    let count = 0;
    await Promise.all(dbs.map(d => {
      if (!d.name) return Promise.resolve();
      return new Promise((resolve) => {
        const req = window.indexedDB.deleteDatabase(d.name);
        req.onsuccess = () => { count++; resolve(); };
        req.onerror = () => resolve();
        req.onblocked = () => resolve();
      });
    }));
    return count;
  })()`);
  console.log(`Cleared all IndexedDB databases (CDP=${cdpDeleted}, in-page=${pageDeleted}).`);
}

async function clearLocalSessionAndExtensionStorage(browserCdp, pageCdp) {
  await pageCdp.send('DOMStorage.enable').catch(() => {});
  for (const origin of ['https://www.sarvam.ai', 'https://sarvam.ai']) {
    await pageCdp.send('DOMStorage.clear', { storageId: { securityOrigin: origin, isLocalStorage: true } }).catch(() => {});
    await pageCdp.send('DOMStorage.clear', { storageId: { securityOrigin: origin, isLocalStorage: false } }).catch(() => {});
    await pageCdp.send('Storage.clearDataForOrigin', { origin, storageTypes: 'local_storage' }).catch(() => {});
  }
  await pageCdp.eval(`(() => {
    try { window.localStorage.clear(); } catch {}
    try { window.sessionStorage.clear(); } catch {}
  })()`);

  let extCleared = 0;
  const { targetInfos } = await browserCdp.send('Target.getTargets');
  const extOrigins = new Set();
  for (const t of targetInfos) {
    if (t.url && t.url.startsWith('chrome-extension://')) {
      try { extOrigins.add(new URL(t.url).origin); } catch {}
      try {
        const { sessionId } = await browserCdp.send('Target.attachToTarget', { targetId: t.targetId, flatten: true });
        await browserCdp.send('Runtime.evaluate', {
          expression: `(() => {
            try { window.localStorage?.clear(); } catch {}
            try { window.sessionStorage?.clear(); } catch {}
            try { chrome?.storage?.local?.clear?.(); } catch {}
            try { chrome?.storage?.session?.clear?.(); } catch {}
            try { chrome?.storage?.sync?.clear?.(); } catch {}
            return true;
          })()`,
        }, sessionId);
        await browserCdp.send('Target.detachFromTarget', { sessionId }).catch(() => {});
        extCleared++;
      } catch {}
    }
  }
  for (const extOrigin of extOrigins) {
    await pageCdp.send('Storage.clearDataForOrigin', { origin: extOrigin, storageTypes: 'all' }).catch(() => {});
  }
  console.log(`Cleared all Local Storage, Session Storage, and Extension Storage (extensions cleared=${extCleared}).`);
}

async function closeDevToolsInspect(browserCdp) {
  const { targetInfos } = await browserCdp.send('Target.getTargets');
  let closed = 0;
  for (const t of targetInfos) {
    if (t.url && t.url.startsWith('devtools://')) {
      const res = await browserCdp.send('Target.closeTarget', { targetId: t.targetId }).catch(() => ({ success: false }));
      if (res?.success) closed++;
    }
  }
  await sleep(300);
  console.log(`Closed Chrome Inspect (DevTools) mode (closed=${closed}).`);
}

async function waitForPageLoad(pageCdp, timeoutMs = 45000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const state = await pageCdp.eval(`document.readyState`).catch(() => '');
    if (state === 'complete') break;
    await sleep(300);
  }
  await sleep(1200);
}

function waitForEnter(promptMsg) {
  console.log(promptMsg);
  return new Promise((resolve) => {
    process.stdin.resume();
    process.stdin.setEncoding('utf8');
    process.stdin.once('data', () => resolve());
  });
}

const HOOK_SCRIPT = `(() => {
  if (window.__SARVAM_HOOKED) return;
  window.__SARVAM_HOOKED = true;
  window.__SARVAM_AUDIO = [];
  const origFetch = window.fetch;
  window.fetch = async function (...args) {
    const res = await origFetch.apply(this, args);
    const url = typeof args[0] === 'string' ? args[0] : (args[0]?.url || '');
    if (!url.includes('logs') && !url.includes('flags') && !url.includes('google') && !url.includes('hubspot')) {
      try {
        const clone = res.clone();
        const ct = clone.headers.get('content-type') || '';
        if (ct.includes('audio') || ct.includes('octet')) {
          const ab = await clone.arrayBuffer();
          const u8 = new Uint8Array(ab);
          let bin = '';
          for (let i = 0; i < u8.length; i++) bin += String.fromCharCode(u8[i]);
          window.__SARVAM_AUDIO.push({ kind: 'fetch-bin', url, ct, b64: btoa(bin) });
        } else if (ct.includes('json')) {
          const txt = await clone.text();
          if (txt.includes('"audios"') || txt.includes('"audio"') || txt.length > 8000) {
            window.__SARVAM_AUDIO.push({ kind: 'fetch-json', url, txt });
          }
        }
      } catch {}
    }
    return res;
  };
  const origCreate = URL.createObjectURL;
  URL.createObjectURL = function (obj) {
    const u = origCreate.apply(this, arguments);
    if (obj instanceof Blob && (obj.type.includes('audio') || obj.size > 6000)) {
      const reader = new FileReader();
      reader.onload = () => {
        window.__SARVAM_AUDIO.push({ kind: 'blob', type: obj.type, dataUrl: reader.result });
      };
      reader.readAsDataURL(obj);
    }
    return u;
  };
  const origDecode = AudioContext.prototype.decodeAudioData;
  AudioContext.prototype.decodeAudioData = function (buf, ...rest) {
    try {
      const u8 = new Uint8Array(buf.slice(0));
      if (u8.length > 6000) {
        let bin = '';
        for (let i = 0; i < u8.length; i++) bin += String.fromCharCode(u8[i]);
        window.__SARVAM_AUDIO.push({ kind: 'decodeAudioData', b64: btoa(bin) });
      }
    } catch {}
    return origDecode.apply(this, [buf, ...rest]);
  };
})()`;

async function main() {
  const opts = parseArgs(process.argv);
  fs.mkdirSync(path.dirname(opts.out), { recursive: true });

  const browserWsUrl = await ensureNormalChrome(opts.port);
  const browserCdp = await new CDPClient(browserWsUrl).connect();

  const targets = await httpGetJson(`http://127.0.0.1:${opts.port}/json/list`);
  let pageTarget = targets.find(t => t.type === 'page' && t.url.includes('sarvam.ai'))
    || targets.find(t => t.type === 'page' && !t.url.startsWith('devtools://'));
  if (!pageTarget) {
    const { targetId } = await browserCdp.send('Target.createTarget', { url: 'https://www.sarvam.ai/' });
    const refreshed = await httpGetJson(`http://127.0.0.1:${opts.port}/json/list`);
    pageTarget = refreshed.find(t => t.id === targetId);
  }

  const pageCdp = await new CDPClient(pageTarget.webSocketDebuggerUrl).connect();
  await pageCdp.send('Page.enable');
  await pageCdp.send('Runtime.enable');
  await pageCdp.send('Network.enable');
  await pageCdp.send('Page.addScriptToEvaluateOnNewDocument', { source: HOOK_SCRIPT });

  if (!opts.skipClear) {
    await pageCdp.send('Page.navigate', { url: 'https://www.sarvam.ai/' });
    await waitForPageLoad(pageCdp);

    await openDevToolsApplicationTab(browserCdp);
    await clearBrowserCacheAndSiteData(pageCdp);
    await clearAllIndexedDB(pageCdp);
    await clearLocalSessionAndExtensionStorage(browserCdp, pageCdp);
    await closeDevToolsInspect(browserCdp);

    await pageCdp.send('Page.reload', { ignoreCache: true });
    await waitForPageLoad(pageCdp);
    console.log('Hard reloaded Sarvam page (ignoreCache=true).');
  } else {
    const curUrl = await pageCdp.eval(`location.href`);
    if (!String(curUrl).includes('sarvam.ai')) {
      await pageCdp.send('Page.navigate', { url: 'https://www.sarvam.ai/' });
      await waitForPageLoad(pageCdp);
    }
    console.log('Reusing already-open verified Sarvam session (--skip-clear).');
  }

  await pageCdp.eval(HOOK_SCRIPT).catch(() => {});

  if (opts.openOnly) {
    console.log('BROWSER_KEPT_OPEN: Sarvam is open in normal Chrome. Verify manually if needed, then run with --skip-clear.');
    browserCdp.close();
    pageCdp.close();
    return;
  }

  // Dismiss cookie modal if visible
  await pageCdp.eval(`(() => {
    const b = Array.from(document.querySelectorAll('button')).find(x => x.innerText?.trim() === 'Reject all');
    if (b) b.click();
  })()`);

  // Find and open Sarvam AI's Text to Speech mode/tab
  await pageCdp.eval(`(() => {
    const tab = document.querySelector('#playground-tab-tts') ||
      Array.from(document.querySelectorAll('[role="tab"], button')).find(x => x.innerText?.includes('Text to Speech'));
    if (tab) { tab.scrollIntoView({ block: 'center' }); tab.click(); }
  })()`);
  for (let i = 0; i < 30; i++) {
    const hasTa = await pageCdp.eval(`Boolean(document.querySelector('textarea[placeholder*="Enter text to convert to speech"]'))`);
    if (hasTa) break;
    await sleep(400);
  }
  await sleep(600);

  // Select Voice Model / Scene & Gender
  const sceneKey = Object.keys(SCENE_VOICES).find(k => k.toLowerCase() === opts.scene.toLowerCase()) || 'Voice agent';
  const genderKey = opts.gender === 'male' ? 'male' : 'female';
  const targetVoice = SCENE_VOICES[sceneKey][genderKey];

  const sceneClicked = await pageCdp.eval(`((sk) => {
    const candidates = Array.from(document.querySelectorAll('button, [role="button"], [role="tab"]'));
    let el = candidates.find(x => (x.getAttribute('aria-label') || '').toLowerCase().startsWith('play ' + sk.toLowerCase() + ' sample'));
    if (!el) el = candidates.find(x => x.innerText && x.innerText.trim().toLowerCase().startsWith(sk.toLowerCase()));
    if (el) { el.scrollIntoView({ block: 'center' }); el.click(); return el.innerText.trim().split('\\n')[0]; }
    return '';
  })(${JSON.stringify(sceneKey)})`);
  await sleep(700);

  await pageCdp.eval(`(({ tv, gk }) => {
    const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
    let pill = btns.find(b => {
      const t = (b.innerText || '').toLowerCase();
      return t.includes(tv.toLowerCase()) && t.includes(gk);
    });
    if (!pill) {
      pill = btns.find(b => (b.innerText || '').toLowerCase().includes(tv.toLowerCase()) && !(b.getAttribute('aria-label') || '').includes('sample'));
    }
    if (pill) { pill.scrollIntoView({ block: 'center' }); pill.click(); }
  })(${JSON.stringify({ tv: targetVoice, gk: genderKey })})`);
  await sleep(500);

  const activeAria = await pageCdp.eval(`(() => {
    const b = Array.from(document.querySelectorAll('button')).find(btn => {
      const a = btn.getAttribute('aria-label') || '';
      return a.startsWith('Generate with') || (a.startsWith('Play ') && !a.includes('sample') && a !== 'Play video');
    });
    return b ? b.getAttribute('aria-label') : '';
  })()`);
  console.log(`Selected VoiceModel/Scene=${sceneKey} (${sceneClicked || 'default'}), Gender=${genderKey}, TargetVoice=${targetVoice}, ActiveButton=${activeAria}`);

  const chunks = chunkText(opts.text, 1800);
  const rawParts = [];

  for (let idx = 0; idx < chunks.length; idx++) {
    await pageCdp.eval(`window.__SARVAM_AUDIO = []`);
    await pageCdp.eval(`((val) => {
      const ta = document.querySelector('textarea[placeholder*="Enter text to convert to speech"]');
      if (!ta) throw new Error('TTS textarea not found');
      ta.scrollIntoView({ block: 'center' });
      ta.focus();
      const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, 'value')?.set;
      if (setter) setter.call(ta, val);
      else ta.value = val;
      ta.dispatchEvent(new Event('input', { bubbles: true }));
      ta.dispatchEvent(new Event('change', { bubbles: true }));
    })(${JSON.stringify(chunks[idx])})`);
    console.log(`Pasted text chunk ${idx + 1}/${chunks.length} (${chunks[idx].length} chars) into TTS box.`);
    await sleep(500);

    const clickPlayBtn = async () => {
      return pageCdp.eval(`((tv) => {
        const btn = document.querySelector('button[aria-label="Play ' + tv + '"]') ||
          document.querySelector('button[aria-label^="Generate with"]') ||
          Array.from(document.querySelectorAll('button.bg-sr-slate')).find(b => b.querySelector('svg'));
        if (!btn) return '';
        btn.scrollIntoView({ block: 'center' });
        btn.click();
        return btn.getAttribute('aria-label') || 'Play';
      })(${JSON.stringify(targetVoice)})`);
    };

    const clickedLabel = await clickPlayBtn();
    console.log(`Clicked Play/Generate button (${clickedLabel}).`);

    let captured = [];
    for (let attempt = 0; attempt < 3; attempt++) {
      for (let t = 0; t < 50; t++) {
        await sleep(500);
        captured = await pageCdp.eval(`window.__SARVAM_AUDIO`) || [];
        if (captured.length > 0) break;
      }
      if (captured.length > 0) break;
      await waitForEnter(
        `WAITING_FOR_MANUAL_VERIFICATION: Chunk ${idx + 1} needs manual verification in the open Chrome window. Please verify in Chrome and press ENTER (or send_input) to retry...`
      );
      await pageCdp.eval(`window.__SARVAM_AUDIO = []`);
      await pageCdp.eval(HOOK_SCRIPT).catch(() => {});
      await clickPlayBtn();
      console.log(`Retrying Play/Generate button after manual verification (chunk ${idx + 1})...`);
    }
    if (captured.length === 0) {
      throw new Error(`No audio captured for chunk ${idx + 1}.`);
    }

    const item = captured[captured.length - 1];
    let buf;
    if (item.kind === 'fetch-json') {
      const obj = JSON.parse(item.txt);
      const b64 = obj.audios?.[0] || obj.audio || obj.data;
      buf = Buffer.from(b64, 'base64');
    } else if (item.kind === 'blob') {
      buf = Buffer.from(item.dataUrl.split(',')[1], 'base64');
    } else {
      buf = Buffer.from(item.b64, 'base64');
    }
    const tmpRaw = path.join('/tmp', `sarvam_chunk_${idx}.wav`);
    fs.writeFileSync(tmpRaw, buf);
    rawParts.push(tmpRaw);
    console.log(`Captured chunk ${idx + 1}/${chunks.length} (${buf.length} bytes)`);
  }

  if (rawParts.length === 1) {
    execFileSync('ffmpeg', ['-y', '-i', rawParts[0], '-af', 'apad=pad_dur=0.35', '-ar', '48000', '-ac', '2', opts.out], { stdio: 'ignore' });
  } else {
    const listTxt = '/tmp/sarvam_concat.txt';
    fs.writeFileSync(listTxt, rawParts.map(p => `file '${p}'`).join('\n'));
    execFileSync('ffmpeg', ['-y', '-f', 'concat', '-safe', '0', '-i', listTxt, '-af', 'apad=pad_dur=0.35', '-ar', '48000', '-ac', '2', opts.out], { stdio: 'ignore' });
  }

  console.log('SAVED_AUDIO:', opts.out);
  browserCdp.close();
  pageCdp.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
