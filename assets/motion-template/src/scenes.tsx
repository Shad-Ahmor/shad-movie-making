import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, F, slab } from "./theme";
import { Burst, ez, Marker, parseRich, Rich, Shock, useSpr } from "./parts";

type P<T> = T & { dur: number };
const SAFE_W = 940; // text never goes wider than this (1080 frame, 70 px margins)

/** Objects land straight (no tilt): depth is used only while things enter. */
const useSway = (_ampY = 0, _ampX = 0) => ({ ry: 0, rx: 0 });

/* ─────────────── giant: 3D block words flip up, auto-fit inside the frame ─────────────── */
export const Giant: React.FC<P<{ lines: string[]; size?: number }>> = ({ lines, size = 230 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { ry, rx } = useSway(9, 3);
  const longest = Math.max(...lines.map((l) => l.replace(/\*/g, "").length));
  const fit = Math.min(size, Math.floor(SAFE_W / (longest * 0.6)));
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 200 }}>
      <div style={{ transform: `perspective(1600px) rotateX(${rx}deg) rotateY(${ry}deg)` }}>
        {lines.map((line, i) => {
          const d = 2 + i * 5;
          const p = spring({ frame: f - d, fps, config: { damping: 12, mass: 0.8, stiffness: 130 } });
          return (
            <div
              key={i}
              style={{
                fontFamily: F.display,
                fontWeight: 800,
                fontSize: fit,
                lineHeight: 1.0,
                letterSpacing: "-0.04em",
                color: C.ink,
                textAlign: "center",
                whiteSpace: "nowrap",
                transformOrigin: "50% 100%",
                transform: `perspective(1200px) rotateX(${(1 - p) * -100}deg) translateY(${(1 - p) * 60}px) translateZ(${(1 - p) * -200}px)`,
                opacity: p > 0.03 ? 1 : 0,
              }}
            >
              <Rich text={line} delay={d + 12} />
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ─────────────── price: a thick invoice card tilts in, a stamp slams with a shockwave ─────────────── */
export const Price: React.FC<P<{ title: string; items: { label: string; value: string }[]; total: string; stamp: string }>> = ({
  title,
  items,
  total,
  stamp,
  dur,
}) => {
  const f = useCurrentFrame();
  const card = useSpr(0, 14);
  const { ry, rx } = useSway(8, 3);
  const hit = Math.round(dur * 0.46);
  const stampS = useSpr(hit, 8);
  const since = f - hit;
  const shake = since > 0 ? Math.sin(since * 2.6) * 18 * Math.exp(-since / 5) : 0;
  const strike = ez(f, hit + 4, hit + 12);
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 300 }}>
      <div style={{ position: "relative", transform: `translateX(${shake}px) translateY(${shake * 0.4}px)` }}>
        <div
          style={{
            width: 830,
            background: C.card,
            borderRadius: 36,
            boxShadow: slab(14),
            padding: "52px 56px 46px",
            transformOrigin: "50% 100%",
            transform: `perspective(1600px) rotateX(${(1 - card) * 70 + rx}deg) rotateY(${ry}deg) translateY(${(1 - card) * 220}px)`,
            opacity: card,
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", fontFamily: F.mono, fontSize: 26, color: C.soft, letterSpacing: "0.05em" }}>
            <span>{title.toUpperCase()}</span>
            <span>#0427</span>
          </div>
          <div style={{ height: 2, background: "#EAE6DD", margin: "28px 0 10px" }} />
          {items.map((it, i) => {
            const a = ez(f, 8 + i * 4, 16 + i * 4);
            return (
              <div
                key={i}
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "baseline",
                  padding: "20px 0",
                  borderBottom: "2px dashed #EAE6DD",
                  opacity: a,
                  transform: `translateX(${(1 - a) * 50}px)`,
                }}
              >
                <span style={{ fontFamily: F.display, fontWeight: 500, fontSize: 42, color: C.ink }}>{it.label}</span>
                <span style={{ fontFamily: F.mono, fontWeight: 700, fontSize: 40, color: C.ink }}>{it.value}</span>
              </div>
            );
          })}
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginTop: 30 }}>
            <span style={{ fontFamily: F.display, fontWeight: 800, fontSize: 50 }}>Total</span>
            <span style={{ position: "relative", fontFamily: F.display, fontWeight: 800, fontSize: 84, letterSpacing: "-0.03em" }}>
              {total}
              <span
                style={{
                  position: "absolute",
                  left: -8,
                  right: -8,
                  top: "52%",
                  height: 10,
                  background: C.hot,
                  transformOrigin: "left",
                  transform: `scaleX(${strike}) rotate(-4deg)`,
                  borderRadius: 6,
                }}
              />
            </span>
          </div>
        </div>
        {/* the stamp lives outside the card so it can fly in from the camera */}
        <div
          style={{
            position: "absolute",
            right: 10,
            top: 150,
            padding: "8px 34px 14px",
            border: `12px solid ${C.hot}`,
            borderRadius: 28,
            color: C.hot,
            fontFamily: F.display,
            fontWeight: 800,
            fontSize: 210,
            lineHeight: 1,
            letterSpacing: "-0.04em",
            background: "rgba(255,255,255,0.88)",
            boxShadow: "0 30px 50px -20px rgba(255,59,47,0.45)",
            transform: `perspective(1200px) translateZ(${(1 - stampS) * 900}px) rotate(-13deg)`,
            opacity: f >= hit ? Math.min(1, stampS * 3) : 0,
          }}
        >
          {stamp}
        </div>
        <Shock at={hit + 3} x={640} y={290} />
        <Burst at={hit + 3} x={640} y={290} spread={340} count={20} />
      </div>
    </AbsoluteFill>
  );
};

/* ─────────────── counter: odometer digits roll inside a drawn ring ─────────────── */
const Digit: React.FC<{ to: number; p: number; h: number; spins: number }> = ({ to, p, h, spins }) => {
  const pos = (to + spins * 10) * p;
  return (
    <span style={{ display: "inline-block", height: h, overflow: "hidden", verticalAlign: "top" }}>
      <span style={{ display: "block", transform: `translateY(${-(pos % 10) * h}px)`, filter: `blur(${(1 - p) * 4}px)` }}>
        {Array.from({ length: 11 }, (_, i) => (
          <span key={i} style={{ display: "block", height: h, lineHeight: `${h}px` }}>
            {i % 10}
          </span>
        ))}
      </span>
    </span>
  );
};

export const Counter: React.FC<P<{ value: number; prefix?: string; suffix?: string; label: string }>> = ({ value, prefix = "", suffix = "", label, dur }) => {
  const f = useCurrentFrame();
  const p = ez(f, 3, Math.round(dur * 0.6));
  const ring = ez(f, 4, Math.round(dur * 0.7));
  const { ry, rx } = useSway(10, 4);
  const digits = String(Math.round(value)).split("").map(Number);
  const H = 330;
  const R = 330;
  const circ = 2 * Math.PI * R;
  const done = Math.round(dur * 0.6);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 260 }}>
      <div style={{ position: "relative", width: 760, height: 760, transform: `perspective(1600px) rotateX(${rx}deg) rotateY(${ry}deg)` }}>
        <svg width="760" height="760" style={{ position: "absolute", inset: 0 }}>
          <circle cx="380" cy="380" r={R} fill="none" stroke="#E3DDD1" strokeWidth="22" />
          <circle
            cx="380"
            cy="380"
            r={R}
            fill="none"
            stroke={C.ink}
            strokeWidth="22"
            strokeLinecap="round"
            strokeDasharray={circ}
            strokeDashoffset={circ * (1 - ring)}
            transform="rotate(-90 380 380)"
          />
        </svg>
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: F.display,
            fontWeight: 800,
            fontSize: H,
            letterSpacing: "-0.05em",
            color: C.ink,
            fontVariantNumeric: "tabular-nums",
          }}
        >
          {prefix}
          {digits.map((d, i) => (
            <Digit key={i} to={d} p={p} h={H} spins={2 + i} />
          ))}
        </div>
        <Burst at={done} x={380} y={380} spread={380} count={18} colors={[C.marker, C.ink, "#FFFFFF"]} />
      </div>
      <div style={{ fontFamily: F.display, fontWeight: 800, fontSize: 96, letterSpacing: "-0.03em", color: C.ink, marginTop: -10, opacity: ez(f, done - 6, done + 4) }}>
        <Marker delay={done}>{suffix.trim()}</Marker>
      </div>
      <div style={{ fontFamily: F.mono, fontWeight: 500, fontSize: 32, color: C.soft, marginTop: 22, letterSpacing: "0.06em", opacity: ez(f, 8, 16) }}>
        {label.toUpperCase()}
      </div>
    </AbsoluteFill>
  );
};

/* ─────────────── steps: a 3D deck of cards falls into place, ticks burst ─────────────── */
const Tick: React.FC<{ at: number }> = ({ at }) => {
  const f = useCurrentFrame();
  const c = ez(f, at, at + 6);
  const d = ez(f, at + 3, at + 11);
  return (
    <div style={{ position: "relative", width: 64, height: 64 }}>
      <svg width="64" height="64" viewBox="0 0 64 64">
        <circle cx="32" cy="32" r="29" fill={c > 0 ? C.ok : "none"} stroke={c > 0 ? C.ok : "#D6D1C6"} strokeWidth="4" style={{ transformOrigin: "32px 32px", transform: `scale(${0.6 + c * 0.4})` }} />
        <path d="M20 33 l8 8 l16 -18" fill="none" stroke="#fff" strokeWidth="6" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="40" strokeDashoffset={40 * (1 - d)} />
      </svg>
      <Burst at={at + 4} x={32} y={32} spread={70} count={10} colors={[C.ok, C.marker, C.ink]} />
    </div>
  );
};

export const Steps: React.FC<P<{ title: string; steps: string[] }>> = ({ title, steps, dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { ry, rx } = useSway(6, 2);
  const gap = Math.max(5, Math.floor((dur * 0.55) / steps.length));
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 230 }}>
      <div
        style={{
          fontFamily: F.display,
          fontWeight: 800,
          fontSize: 136,
          letterSpacing: "-0.04em",
          color: C.ink,
          marginBottom: 46,
          opacity: ez(f, 0, 8),
        }}
      >
        <Rich text={title} delay={6} />
      </div>
      <div style={{ transform: `perspective(1800px) rotateX(${rx}deg) rotateY(${ry}deg)` }}>
        {steps.map((s, i) => {
          const a = spring({ frame: f - (4 + i * 3), fps, config: { damping: 13, mass: 0.7, stiffness: 140 } });
          return (
            <div
              key={i}
              style={{
                width: 880,
                display: "flex",
                alignItems: "center",
                gap: 28,
                background: C.card,
                borderRadius: 26,
                boxShadow: slab(8),
                padding: "24px 34px",
                marginBottom: 24,
                transformOrigin: "50% 0%",
                transform: `perspective(1400px) rotateX(${(1 - a) * -85}deg) translateZ(${(1 - a) * -260}px)`,
                opacity: a > 0.02 ? 1 : 0,
              }}
            >
              <Tick at={12 + i * gap} />
              <span style={{ fontFamily: F.mono, fontWeight: 700, fontSize: 30, color: C.soft }}>0{i + 1}</span>
              <span style={{ fontFamily: F.display, fontWeight: 700, fontSize: 46, color: C.ink }}>{s}</span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ─────────────── versus: cards flip in; the weak one falls back in depth, the good one comes forward ─────────────── */
type Side = { title: string; points: string[] };
const SideCard: React.FC<{ side: Side; good: boolean; at: number }> = ({ side, good, at }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame: f - (good ? 6 : 0), fps, config: { damping: 13, mass: 0.8, stiffness: 120 } });
  const judged = ez(f, at, at + 10);
  const flipY = (1 - enter) * (good ? 80 : -80);
  const z = good ? judged * 140 : judged * -320;
  const tilt = 0;
  return (
    <div
      style={{
        width: 860,
        background: C.card,
        borderRadius: 30,
        boxShadow: slab(good ? 12 : 8),
        padding: "36px 44px",
        marginBottom: 40,
        position: "relative",
        opacity: enter > 0.02 ? 1 - (good ? 0 : judged * 0.35) : 0,
        transform: `perspective(1500px) rotateY(${flipY}deg) translateZ(${z}px) rotateX(${tilt}deg)`,
        filter: `grayscale(${good ? 0 : judged})`,
        outline: good ? `${7 * judged}px solid ${C.ink}` : "none",
      }}
    >
      <div style={{ fontFamily: F.display, fontWeight: 800, fontSize: 58, letterSpacing: "-0.02em", color: C.ink, marginBottom: 14 }}>
        {good ? <Marker delay={at + 4}>{side.title}</Marker> : side.title}
      </div>
      {side.points.map((p, i) => (
        <div key={i} style={{ fontFamily: F.display, fontWeight: 500, fontSize: 40, color: C.soft, padding: "6px 0" }}>
          {good ? "✓ " : "– "}
          {p}
        </div>
      ))}
      <div
        style={{
          position: "absolute",
          right: 34,
          top: 26,
          width: 116,
          height: 116,
          borderRadius: 60,
          background: good ? C.ok : C.hot,
          color: "#fff",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: F.display,
          fontWeight: 800,
          fontSize: 72,
          boxShadow: `0 10px 0 ${good ? "#0F7A35" : "#B3261E"}, 0 24px 30px -10px rgba(0,0,0,0.3)`,
          transform: `perspective(800px) translateZ(${(1 - judged) * 500}px) rotate(${(1 - judged) * -60}deg)`,
          opacity: judged > 0.02 ? 1 : 0,
        }}
      >
        {good ? "✓" : "✕"}
      </div>
      {good ? <Burst at={at + 9} x={792} y={84} spread={200} count={16} colors={[C.ok, C.marker, C.ink, "#FFFFFF"]} /> : null}
    </div>
  );
};

export const Versus: React.FC<P<{ left: Side; right: Side }>> = ({ left, right, dur }) => {
  const at = Math.round(dur * 0.4);
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 290 }}>
      <SideCard side={left} good={false} at={at} />
      <SideCard side={right} good at={at + 7} />
    </AbsoluteFill>
  );
};

/* ─────────────── cta: a tilted phone, the keyword types in, a DM flies out at the camera ─────────────── */
export const Cta: React.FC<P<{ keyword: string; dm: string; handle?: string }>> = ({ keyword, dm, handle = "yourhandle" }) => {
  const f = useCurrentFrame();
  const phone = useSpr(0, 14);
  const typeStart = 14;
  const typed = Math.max(0, Math.min(keyword.length, Math.floor((f - typeStart) / 2.2)));
  const doneAt = typeStart + Math.ceil(keyword.length * 2.2);
  const press = f > doneAt + 2 && f < doneAt + 7 ? 0.85 : 1;
  const sent = f > doneAt + 4;
  const dmS = useSpr(doneAt + 12, 10);
  const caretOn = Math.floor(f / 8) % 2 === 0 && !sent;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 150 }}>
      <div
        style={{
          width: 700,
          height: 1180,
          borderRadius: 96,
          background: "#1B1B1B",
          padding: 20,
          boxShadow: "0 3px 0 #333, 0 6px 0 #2a2a2a, 0 10px 0 #222, 0 60px 90px -30px rgba(0,0,0,0.55)",
          transform: `perspective(1800px) rotateX(${(1 - phone) * 30}deg) translateY(${(1 - phone) * 300}px)`,
          opacity: phone,
        }}
      >
        <div style={{ width: "100%", height: "100%", borderRadius: 78, background: C.bg, overflow: "hidden", position: "relative" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 18, padding: "60px 40px 24px" }}>
            <div style={{ width: 70, height: 70, borderRadius: 40, background: `conic-gradient(${C.hot}, ${C.marker}, ${C.hot})`, padding: 5 }}>
              <div style={{ width: "100%", height: "100%", borderRadius: 40, background: C.ink }} />
            </div>
            <span style={{ fontFamily: F.display, fontWeight: 700, fontSize: 36, color: C.ink }}>@{handle}</span>
          </div>
          <div
            style={{
              margin: "0 30px",
              height: 560,
              borderRadius: 40,
              background: `linear-gradient(160deg, ${C.ink}, #3A3A3A)`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              color: C.bg,
              fontFamily: F.display,
              fontWeight: 800,
              fontSize: 110,
              letterSpacing: "-0.04em",
            }}
          >
            <Marker delay={doneAt} color={C.marker}>
              <span style={{ color: C.ink, padding: "0 10px" }}>FREE</span>
            </Marker>
          </div>
          <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 34, color: C.soft, padding: "26px 40px 0" }}>Comment karo 👇</div>
          <div
            style={{
              position: "absolute",
              left: 30,
              right: 30,
              bottom: 50,
              display: "flex",
              alignItems: "center",
              gap: 18,
              background: C.card,
              borderRadius: 50,
              boxShadow: slab(6),
              padding: "18px 18px 18px 30px",
            }}
          >
            <div style={{ flex: 1, fontFamily: F.display, fontWeight: 800, fontSize: 52, letterSpacing: "0.02em", color: C.ink }}>
              {keyword.slice(0, typed)}
              <span style={{ opacity: caretOn ? 1 : 0, fontWeight: 500 }}>|</span>
            </div>
            <div
              style={{
                width: 88,
                height: 88,
                borderRadius: 50,
                background: sent ? C.ink : "#E3DFD5",
                color: sent ? C.marker : C.soft,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontSize: 42,
                transform: `scale(${press})`,
              }}
            >
              ➤
            </div>
          </div>
        </div>
      </div>
      {/* the DM leaves the phone and comes toward the camera */}
      <div
        style={{
          position: "absolute",
          right: 60,
          top: 700,
          maxWidth: 660,
          background: C.ink,
          color: C.bg,
          borderRadius: "40px 40px 10px 40px",
          padding: "30px 40px",
          fontFamily: F.display,
          fontWeight: 700,
          fontSize: 52,
          boxShadow: "0 8px 0 #000, 0 40px 60px -20px rgba(0,0,0,0.5)",
          transform: `perspective(1400px) translateZ(${dmS * 160}px) translateY(${(1 - dmS) * 140}px) rotateY(${(1 - dmS) * 40}deg) scale(${0.6 + dmS * 0.4})`,
          transformOrigin: "right bottom",
          opacity: dmS,
        }}
      >
        <div style={{ fontFamily: F.mono, fontSize: 24, color: C.marker, marginBottom: 10, letterSpacing: "0.06em" }}>NEW MESSAGE</div>
        {dm}
      </div>
      <Burst at={doneAt + 5} x={820} y={1240} spread={170} count={12} colors={[C.marker, C.ink, "#FFFFFF"]} />
    </AbsoluteFill>
  );
};

export const SCENES = { giant: Giant, price: Price, counter: Counter, steps: Steps, versus: Versus, cta: Cta } as const;
export type SceneType = keyof typeof SCENES;
// kept exported for agents that build new scene types
export { parseRich, interpolate };
