import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import { createRequire } from 'module';

['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy'].forEach(k => delete process.env[k]);

const require = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = require('playwright'));
} catch {
  const path = require('path');
  const os = require('os');
  ({ chromium } = require(path.join(os.homedir(), '.gemini/antigravity/scratch/google-flow-mcp/node_modules/playwright')));
}

function parseArgs(argv) {
  const opts = {
    text: '',
    textFile: '',
    gender: 'female',
    scene: 'Storytelling',
    out: path.join(process.env.HOME || '/tmp', 'Downloads', `sarvam_tts_${Date.now()}.mp3`),
    headless: false,
    cdp: '',
  };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--text' && argv[i + 1]) opts.text = argv[++i];
    else if (a === '--text-file' && argv[i + 1]) opts.textFile = argv[++i];
    else if (a === '--gender' && argv[i + 1]) opts.gender = argv[++i].toLowerCase();
    else if (a === '--scene' && argv[i + 1]) opts.scene = argv[++i];
    else if (a === '--out' && argv[i + 1]) opts.out = argv[++i];
    else if (a === '--cdp' && argv[i + 1]) opts.cdp = argv[++i];
    else if (a === '--headless') opts.headless = true;
  }
  if (opts.textFile && fs.existsSync(opts.textFile)) {
    opts.text = fs.readFileSync(opts.textFile, 'utf8').trim();
  }
  if (!opts.text) {
    console.error('Error: --text or --text-file is required.');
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

async function main() {
  const opts = parseArgs(process.argv);
  const outDir = path.dirname(opts.out);
  fs.mkdirSync(outDir, { recursive: true });

  const browser = opts.cdp
    ? await chromium.connectOverCDP(opts.cdp)
    : await chromium.launch({
        headless: opts.headless,
        executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
      });
  const context = opts.cdp
    ? (browser.contexts()[0] || await browser.newContext({ viewport: { width: 1440, height: 1000 } }))
    : await browser.newContext({ viewport: { width: 1440, height: 1000 } });
  const page = opts.cdp && context.pages().length > 0 ? context.pages()[0] : await context.newPage();

  // Lossless in-page audio capture hooks
  await page.addInitScript(() => {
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
  });

  await page.goto('https://www.sarvam.ai/', { waitUntil: 'networkidle', timeout: 60000 });

  // Dismiss cookie modal if visible
  const reject = page.getByRole('button', { name: 'Reject all' });
  if (await reject.isVisible().catch(() => false)) await reject.click();

  // Navigate to Text to Speech tab cleanly
  const ttsTab = page.locator('#playground-tab-tts');
  await ttsTab.evaluate(el => el.scrollIntoView({ block: 'center' }));
  await page.waitForTimeout(400);
  await ttsTab.click({ force: true });
  await page.locator('textarea[placeholder*="Enter text to convert to speech"]').first().waitFor({ state: 'visible', timeout: 15000 });
  await page.waitForTimeout(600);

  // Select Scene cleanly (scroll into view & click via JS to avoid cookie overlay)
  const sceneKey = Object.keys(SCENE_VOICES).find(k => k.toLowerCase() === opts.scene.toLowerCase()) || 'Voice agent';
  await page.evaluate((sk) => {
    const el = Array.from(document.querySelectorAll('button, [role="button"], div')).find(
      x => x.innerText && x.innerText.trim().startsWith(sk)
    );
    if (el) { el.scrollIntoView({ block: 'center' }); el.click(); }
  }, sceneKey);
  await page.waitForTimeout(700);

  // Select Gender Voice Pill & strictly verify Generate button aria-label
  const targetVoice = SCENE_VOICES[sceneKey][opts.gender === 'male' ? 'male' : 'female'];
  await page.evaluate((tv) => {
    const btns = Array.from(document.querySelectorAll('button'));
    const pill = btns.find(b => b.innerText && b.innerText.includes(tv) && (b.innerText.includes('Male') || b.innerText.includes('Female')));
    if (pill) { pill.scrollIntoView({ block: 'center' }); pill.click(); }
  }, targetVoice);
  await page.waitForTimeout(500);

  const activeAria = await page.evaluate(() => {
    const b = document.querySelector('button[aria-label^="Generate with"], button[aria-label^="Play "]');
    return b ? b.getAttribute('aria-label') : '';
  });
  console.log(`Selected Scene=${sceneKey}, TargetVoice=${targetVoice}, ActiveButton=${activeAria}`);
  if (activeAria && !activeAria.toLowerCase().includes(targetVoice.toLowerCase())) {
    throw new Error(`Voice switch failed: expected ${targetVoice}, got ${activeAria}`);
  }

  const chunks = chunkText(opts.text, 1800);
  const rawParts = [];

  for (let idx = 0; idx < chunks.length; idx++) {
    await page.evaluate(() => { window.__SARVAM_AUDIO = []; });
    const ta = page.locator('textarea[placeholder*="Enter text to convert to speech"]').first();
    await ta.waitFor({ state: 'attached', timeout: 15000 });
    await ta.fill(chunks[idx], { force: true });
    await page.waitForTimeout(500);

    const genBtn = page.locator('button[aria-label^="Generate with"]').first();
    await genBtn.waitFor({ state: 'attached', timeout: 10000 });
    await genBtn.evaluate(el => { el.scrollIntoView({ block: 'center' }); el.click(); });

    // Wait up to 25s for audio capture
    let captured = [];
    for (let t = 0; t < 50; t++) {
      await page.waitForTimeout(500);
      captured = await page.evaluate(() => window.__SARVAM_AUDIO);
      if (captured.length > 0) break;
    }
    if (captured.length === 0) {
      throw new Error(`No audio captured for chunk ${idx + 1}. Sarvam may have rate-limited or changed endpoint.`);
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

  await browser.close();

  // Normalize / concatenate via ffmpeg with 0.35s clean tail pad so speech never cuts off abruptly
  if (rawParts.length === 1) {
    execFileSync('ffmpeg', ['-y', '-i', rawParts[0], '-af', 'apad=pad_dur=0.35', '-ar', '48000', '-ac', '2', opts.out], { stdio: 'ignore' });
  } else {
    const listTxt = '/tmp/sarvam_concat.txt';
    fs.writeFileSync(listTxt, rawParts.map(p => `file '${p}'`).join('\n'));
    execFileSync('ffmpeg', ['-y', '-f', 'concat', '-safe', '0', '-i', listTxt, '-af', 'apad=pad_dur=0.35', '-ar', '48000', '-ac', '2', opts.out], { stdio: 'ignore' });
  }
  console.log('SAVED_AUDIO:', opts.out);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
