/**
 * Puppet Motion Studio — Safed Noor (Pure White Radiant Veil) Renderer & Detector
 * Ensures NO Prophet (Nabi/Paigambar/Messenger), their Wives, or Sacred Family (Ahl al-Bayt)
 * is ever drawn with a visible face, skin, limbs, or human body silhouette.
 * Covers their entire presence in luminous Pure White Noor (#FFFFFF) so nobody can imagine their body.
 *
 * Pure deterministic function of (ctx, x, y, opts) — safe for 60fps parallel Chrome rendering.
 */
(function (global) {
  'use strict';

  const TAU = Math.PI * 2;

  function clamp(v, lo = 0, hi = 1) {
    return Math.max(lo, Math.min(hi, v));
  }

  function hash(n) {
    const s = Math.sin(n * 127.1 + 311.7) * 43758.5453123;
    return s - Math.floor(s);
  }

  // Multilingual detector for Prophets, Messengers, Wives & Sacred Family
  const SACRED_PATTERNS = [
    // Titles
    /\b(?:nabi|paigambar|paighambar|paygambar|pegambar|rasool|rasul|prophet|messenger|paigambaron|ambiya|anbiya|nabuwat|risalat)\b/i,
    /\b(?:azwaj(?:-e-mutahharat)?|ummahat[- ]?ul[- ]?momineen|ahl[- ]?(?:e|al)[- ]?bayt|ahlul[- ]?bayt|ahle[- ]?bait|khandan[- ]?e[- ]?nabuwat|nabi\s+ki\s+biwi|prophet(?:'s)?\s+(?:wife|wives|family))\b/i,
    /(?:नबी|पैगंबर|पैग़ंबर|पैग़म्बर|रसूल|अंबिया|अहले\s*बैत)/,
    /(?:نبي|رسول|الأنبياء|النبي|صلى الله عليه وسلم|أهل البيت)/,
    // Prophets (AS / ﷺ) — avoiding false positives on HUD, a lot, job, Adam Smith
    /\b(?:hazrat|prophet|nabi|paigambar|baba)?\s*adam\b(?!\s+(?:smith|sandler|driver|levine))/i,
    /\b(?:sheeth|shis|idris|nuh|nooh|salih|saleh|ibrahim|abraham|ismail|ishmael|ishaq|isaac|yaqub|jacob|yusuf|yousuf|joseph|ayub|ayyub|shuaib|musa|moses|harun|haroon|aaron|dhul[- ]?kifl|zul[- ]?kifl|dawud|dawood|david|sulaiman|suleman|solomon|ilyas|elijah|al[- ]?yasa|yunus|jonah|zakariya|yahya|khidr|khizr)\b/i,
    /\b(?:hazrat|prophet|nabi|paigambar|paighambar|masih|messiah)\s+(?:hud|hood|lut|loot|lot|isa|jesus|job)\b|\b(?:hud|lut|loot|isa)\s*\(\s*a\.?s\.?\s*\)|\bqaum[- ]e[- ](?:hud|lut)\b|\bisa\s+(?:ibn|bin)\s+maryam\b|\bjesus\s+(?:pbuh|as)\b/i,
    /\b(?:muhammad|mohammad|mohammed|rasoolallah|rasulullah|nabi[- ]e[- ]kareem)\b|\b(?:hazrat|prophet|nabi|paigambar)\s+(?:ahmad|mustafa)\b|ﷺ/i,
    /(?:आदम|शीस|इदरीस|नूह|हूद|सालेह|इब्राहीम|लूत|इस्माईल|इसहाक़|याक़ूब|यूसुफ|यूसुफ़|अय्यूब|शुऐब|मूसा|हारून|दाऊद|सुलेमान|इलियास|यूनुस|ज़करिया|यहया|ईसा|मुहम्मद|मोहम्मद|मुस्तफा)/,
    // Wives & Mothers of Prophets / Sacred Family (Azwaj-e-Mutahharat & Ahl al-Bayt)
    /\bhawwa\b|\b(?:bibi|hazrat|syeda)\s+hawa\b|\badam\s+(?:and|aur|&)\s+hawa\b|\bhawa\s*\(\s*a\.?s\.?\s*\)|हव्वा|حواء/i,
    /\b(?:khadijah?|aisha|ayesha|hajirah?|hajra|asiya|aasiya|hafsa|safiyyah?|mariyah?|umm\s+salamah?|fatimah?|maryam)\b|\b(?:bibi|hazrat|syeda|lady)\s+(?:sarah?|hajar|zainab)\b|\b(?:sarah?|hajar)\s*\(\s*(?:a\.?s\.?|r\.?a\.?)\s*\)/i,
    /\b(?:hazrat|bibi|maula|imam|syeda)\s+(?:ali|hasan|hassan|huss?ain|husayn|abbas|zainab)\b|\b(?:ali|hasan|huss?ain)\s*\(\s*(?:r\.?a\.?|a\.?s\.?)\s*\)/i,
    /(?:बीबी\s*सारा|हाजरा|आसिया|खदीजा|आयशा|हफ्सा|सफिया|फ़ातिमा|फातिमा|मरयम|इमाम\s*हसन|इमाम\s*हुसैन|हज़रत\s*अली|خديجة|عائشة|فاطمة|مريم)/,
  ];

  function containsSacredReference(text) {
    if (!text) return false;
    const s = String(text);
    for (let i = 0; i < SACRED_PATTERNS.length; i++) {
      if (SACRED_PATTERNS[i].test(s)) return true;
    }
    return false;
  }

  function inspectCuesForNoor(cues) {
    if (!Array.isArray(cues)) return [];
    return cues
      .filter((c) => containsSacredReference(c && (c.text || c.raw || c.vo || '')))
      .map((c) => ({
        id: c.id || null,
        start_s: c.start_ms != null ? c.start_ms / 1000 : (c.t != null ? c.t : 0),
        end_s: c.end_ms != null ? c.end_ms / 1000 : (c.end != null ? c.end : 0),
        text: c.text || c.raw || c.vo || '',
      }));
  }

  /**
   * Draw an amorphous, pure white radiant Safed Noor presence anchored at bottom-center (x, y).
   * Completely obscures any human form — NO head, NO shoulders, NO eyes, NO arms, NO legs, NO rods.
   *
   * @param {CanvasRenderingContext2D} ctx
   * @param {number} x - Ground/center X
   * @param {number} y - Ground/base Y
   * @param {object} opts
   *   - kind: 'prophet' | 'wife' | 'family' | 'group' (default 'prophet')
   *   - scale: number (default 1)
   *   - alpha: number (default 1)
   *   - t: number seconds for 60fps living shimmer (default 0)
   *   - brightStage: boolean (true on Whiteboard/Watercolor/Woodcut bright paper so Noor glows cleanly)
   *   - rays: boolean (default true for prophet, soft for wife/family)
   *   - particles: boolean (default true)
   */
  function drawSafedNoor(ctx, x, y, opts) {
    const o = opts || {};
    const kind = o.kind || 'prophet';
    const scale = o.scale == null ? 1 : o.scale;
    const alpha = clamp(o.alpha == null ? 1 : o.alpha, 0, 1);
    const t = o.t || 0;
    const brightStage = !!o.brightStage;
    const showRays = o.rays !== false;
    const showParticles = o.particles !== false;

    if (alpha <= 0.01 || scale <= 0.01) return;

    const breathe = 1 + 0.035 * Math.sin(t * 2.1 + x * 0.01);
    const shimmer = 0.92 + 0.08 * Math.sin(t * 4.3 + y * 0.01);

    // Proportions are pure light-cloud/pillar geometry — intentionally NOT anatomical head/body ratios
    const isGroup = kind === 'group';
    const baseW = (isGroup ? 190 : kind === 'prophet' ? 112 : 104) * scale * breathe;
    const baseH = (kind === 'prophet' ? 320 : isGroup ? 280 : 275) * scale * breathe;
    const cy = y - baseH * 0.48;

    ctx.save();
    ctx.globalAlpha = alpha;

    // 1. On bright paper/whiteboard stages, lay a subtle warm celestial ivory-gold contrast halo
    //    so the dazzling pure-white (#FFFFFF) Noor pillar separates cleanly from #FAF9F5 / #F2E7D3 paper.
    if (brightStage) {
      const haloR = Math.max(baseW, baseH) * 0.78;
      const bgRim = ctx.createRadialGradient(x, cy, baseW * 0.25, x, cy, haloR);
      bgRim.addColorStop(0, 'rgba(255, 248, 224, 0.85)');
      bgRim.addColorStop(0.55, 'rgba(232, 198, 128, 0.34)');
      bgRim.addColorStop(1, 'rgba(232, 198, 128, 0)');
      ctx.fillStyle = bgRim;
      ctx.beginPath();
      ctx.ellipse(x, cy, haloR * 0.92, haloR * 1.05, 0, 0, TAU);
      ctx.fill();
    }

    // 2. Celestial outer radiant white atmospheric aura (fills space softly without human silhouette)
    const auraR = Math.max(baseW * 1.55, baseH * 0.76);
    const outer = ctx.createRadialGradient(x, cy, baseW * 0.14, x, cy, auraR);
    outer.addColorStop(0, `rgba(255, 255, 255, ${0.98 * shimmer})`);
    outer.addColorStop(0.32, `rgba(255, 254, 248, ${0.78 * shimmer})`);
    outer.addColorStop(0.62, `rgba(255, 249, 230, ${0.34 * shimmer})`);
    outer.addColorStop(1, 'rgba(255, 255, 255, 0)');
    ctx.fillStyle = outer;
    ctx.beginPath();
    ctx.ellipse(x, cy, auraR * 0.85, auraR * 1.02, 0, 0, TAU);
    ctx.fill();

    // 3. Soft ascending divine Safed Noor rays (subtle rotating shafts)
    if (showRays) {
      const rayCount = kind === 'prophet' ? 12 : 8;
      ctx.save();
      ctx.translate(x, cy - baseH * 0.06);
      for (let i = 0; i < rayCount; i++) {
        const a = (i / rayCount) * TAU + t * (i % 2 === 0 ? 0.09 : -0.07);
        const len = baseH * (0.55 + 0.22 * Math.sin(t * 1.9 + i * 1.7));
        const w0 = 5 * scale;
        const w1 = (22 + (i % 3) * 8) * scale;
        ctx.save();
        ctx.rotate(a);
        const rg = ctx.createLinearGradient(0, 0, 0, -len);
        rg.addColorStop(0, 'rgba(255, 255, 255, 0.72)');
        rg.addColorStop(0.55, 'rgba(255, 253, 244, 0.22)');
        rg.addColorStop(1, 'rgba(255, 255, 255, 0)');
        ctx.fillStyle = rg;
        ctx.beginPath();
        ctx.moveTo(-w0, 0);
        ctx.lineTo(-w1, -len);
        ctx.lineTo(w1, -len);
        ctx.lineTo(w0, 0);
        ctx.closePath();
        ctx.fill();
        ctx.restore();
      }
      ctx.restore();
    }

    // 4. Vertical heavenly Noor beam connecting softly upward (subtle on prophet/group)
    if (kind === 'prophet' || isGroup) {
      const beamW = baseW * 0.62;
      const beamTop = cy - baseH * 0.95;
      const bg = ctx.createLinearGradient(0, beamTop, 0, y);
      bg.addColorStop(0, 'rgba(255, 255, 255, 0)');
      bg.addColorStop(0.35, 'rgba(255, 255, 255, 0.42)');
      bg.addColorStop(0.72, 'rgba(255, 255, 255, 0.85)');
      bg.addColorStop(1, 'rgba(255, 255, 255, 0.12)');
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.moveTo(x - beamW * 0.38, beamTop);
      ctx.lineTo(x + beamW * 0.38, beamTop);
      ctx.lineTo(x + beamW * 0.72, y);
      ctx.lineTo(x - beamW * 0.72, y);
      ctx.closePath();
      ctx.fill();
    }

    // 5. Dense OPAQUE Pure White Noor Cloud-Veil Core (#FFFFFF)
    //    Multi-lobe soft billowing white radiance completely concealing any physical body inside.
    const lobes = isGroup
      ? [
          [0, -baseH * 0.46, baseW * 0.62, baseH * 0.48],
          [-baseW * 0.36, -baseH * 0.34, baseW * 0.38, baseH * 0.36],
          [baseW * 0.36, -baseH * 0.34, baseW * 0.38, baseH * 0.36],
        ]
      : [
          [0, -baseH * 0.48, baseW * 0.56, baseH * 0.46],
          [Math.sin(t * 1.4) * 4 * scale, -baseH * 0.64, baseW * 0.42, baseH * 0.32],
          [Math.cos(t * 1.2) * 3 * scale, -baseH * 0.24, baseW * 0.64, baseH * 0.28],
        ];

    ctx.save();
    ctx.shadowColor = brightStage ? 'rgba(245, 224, 165, 0.85)' : 'rgba(255, 255, 255, 0.95)';
    ctx.shadowBlur = 32 * scale;
    for (let i = 0; i < lobes.length; i++) {
      const [dx, dy, rx, ry] = lobes[i];
      const lg = ctx.createRadialGradient(x + dx, y + dy, rx * 0.1, x + dx, y + dy, Math.max(rx, ry));
      lg.addColorStop(0, 'rgba(255, 255, 255, 1.0)');
      lg.addColorStop(0.68, 'rgba(255, 255, 255, 0.96)');
      lg.addColorStop(1, 'rgba(255, 255, 255, 0.0)');
      ctx.fillStyle = lg;
      ctx.beginPath();
      ctx.ellipse(x + dx, y + dy, rx, ry, 0, 0, TAU);
      ctx.fill();
    }

    // Solid opaque #FFFFFF inner core guarantee — zero transparency bleed-through of any silhouette behind!
    ctx.fillStyle = '#FFFFFF';
    ctx.beginPath();
    ctx.ellipse(x, cy, baseW * 0.38, baseH * 0.34, 0, 0, TAU);
    ctx.fill();
    ctx.restore();

    // 6. Soft ground pool of Safed Noor light
    const gPool = ctx.createRadialGradient(x, y, 4, x, y, baseW * 0.92);
    gPool.addColorStop(0, 'rgba(255, 255, 255, 0.85)');
    gPool.addColorStop(0.55, 'rgba(255, 252, 240, 0.35)');
    gPool.addColorStop(1, 'rgba(255, 255, 255, 0)');
    ctx.fillStyle = gPool;
    ctx.beginPath();
    ctx.ellipse(x, y, baseW * 0.92, 22 * scale, 0, 0, TAU);
    ctx.fill();

    // 7. Gentle floating pure-white Noor motes (60fps alive)
    if (showParticles) {
      const count = kind === 'prophet' ? 14 : 10;
      for (let i = 0; i < count; i++) {
        const phase = (t * (0.28 + hash(i * 7 + 1) * 0.25) + hash(i * 13 + 3)) % 1;
        const px = x + (hash(i * 19 + 5) - 0.5) * baseW * 1.4 + Math.sin(t * 2 + i) * 8 * scale;
        const py = y - phase * baseH * 1.15;
        const pa = Math.sin(phase * Math.PI) * 0.88;
        const pr = (1.6 + hash(i * 29) * 2.4) * scale;
        ctx.fillStyle = `rgba(255, 255, 255, ${pa})`;
        ctx.beginPath();
        ctx.arc(px, py, pr, 0, TAU);
        ctx.fill();
      }
    }

    ctx.restore();
  }

  /**
   * Failsafe Veil: Completely blankets any rectangular region (e.g. from an underlying photo or legacy clip)
   * with dense opaque Pure White Safed Noor so nothing inside can be seen or imagined.
   */
  function coverWithSafedNoor(ctx, x, y, w, h, t, opts) {
    const cx = x + w * 0.5;
    const baseY = y + h * 0.95;
    const scale = Math.max(w / 140, h / 300, 0.7);
    drawSafedNoor(ctx, cx, baseY, Object.assign({}, opts, { scale, t: t || 0 }));
  }

  global.SAFED_NOOR = {
    drawSafedNoor,
    coverWithSafedNoor,
    containsSacredReference,
    inspectCuesForNoor,
    SACRED_PATTERNS,
  };
})(typeof window !== 'undefined' ? window : globalThis);
