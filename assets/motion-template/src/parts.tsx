import React from "react";
import { AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, F } from "./theme";

export const ease = Easing.bezier(0.22, 1, 0.36, 1);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** 0→1 between frame a and b (eased), or mapped to [from, to]. */
export const ez = (f: number, a: number, b: number, from = 0, to = 1) =>
  interpolate(f, [a, b], [from, to], { ...clamp, easing: ease });

export const useSpr = (delay = 0, damping = 13) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - delay, fps, config: { damping, mass: 0.7, stiffness: 150 } });
};

/** "Ye *word* bold" → parts; the word between * gets the highlighter. */
export const parseRich = (s: string) =>
  s
    .split(/(\*[^*]+\*)/)
    .filter(Boolean)
    .map((p) => (p.startsWith("*") && p.endsWith("*") ? { t: p.slice(1, -1), hi: true } : { t: p, hi: false }));

export const Marker: React.FC<{ children: React.ReactNode; delay: number; color?: string }> = ({ children, delay, color = C.marker }) => {
  const f = useCurrentFrame();
  const p = ez(f, delay, delay + 9);
  return (
    <span style={{ position: "relative", display: "inline-block", whiteSpace: "nowrap" }}>
      <span
        style={{
          position: "absolute",
          left: "-0.07em",
          right: "-0.07em",
          top: "0.16em",
          bottom: "0.04em",
          background: color,
          transformOrigin: "left center",
          transform: `scaleX(${p}) skewX(-7deg)`,
          borderRadius: "0.06em",
        }}
      />
      <span style={{ position: "relative" }}>{children}</span>
    </span>
  );
};

export const Rich: React.FC<{ text: string; delay: number }> = ({ text, delay }) => (
  <>
    {parseRich(text).map((p, i) =>
      p.hi ? (
        <Marker key={i} delay={delay}>
          {p.t}
        </Marker>
      ) : (
        <span key={i}>{p.t}</span>
      ),
    )}
  </>
);

/** Small bottom caption, words land one by one; *word* is bold with the highlighter. */
export const Caption: React.FC<{ text?: string; dur: number }> = ({ text, dur }) => {
  const f = useCurrentFrame();
  if (!text) return null;
  const words = text.split(" ");
  const out = 1 - ez(f, dur - 7, dur - 1);
  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        right: 90,
        bottom: 300,
        textAlign: "center",
        fontFamily: F.display,
        fontSize: 52,
        lineHeight: 1.3,
        color: C.ink,
        opacity: out,
      }}
    >
      {words.map((w, i) => {
        const d = 5 + i * 2.4;
        const a = ez(f, d, d + 6);
        const m = w.match(/^\*(.+)\*([.,!?]*)$/);
        return (
          <span key={i} style={{ display: "inline-block", opacity: a, transform: `translateY(${(1 - a) * 18}px)`, marginRight: "0.28em" }}>
            {m ? (
              <span style={{ fontWeight: 800 }}>
                <Marker delay={d + 3}>{m[1]}</Marker>
                {m[2]}
              </span>
            ) : (
              <span style={{ fontWeight: 500 }}>{w}</span>
            )}
          </span>
        );
      })}
    </div>
  );
};

export const Background: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 60% at 50% 42%, rgba(255,255,255,0.55), transparent 70%)" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 120% 90% at 50% 50%, transparent 55%, rgba(17,17,17,0.10))" }} />
  </AbsoluteFill>
);

export const Grain: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.07, pointerEvents: "none" }}>
      <svg width="100%" height="100%">
        <filter id="g">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(f / 2) % 9} />
        </filter>
        <rect width="100%" height="100%" filter="url(#g)" />
      </svg>
    </AbsoluteFill>
  );
};

/** 3D zoom-through: each scene flies in from depth and leaves past the camera. */
export const SceneWrap: React.FC<{ dur: number; children: React.ReactNode }> = ({ dur, children }) => {
  const f = useCurrentFrame();
  const inP = ez(f, 0, 13);
  const outP = interpolate(f, [dur - 9, dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const z = interpolate(inP, [0, 1], [-700, 0]) + outP * 900 + (f / dur) * 60;
  const rx = (1 - inP) * 22;
  const blur = (1 - inP) * 14 + outP * 16;
  return (
    <AbsoluteFill
      style={{
        opacity: Math.min(inP * 1.6, 1 - outP),
        transform: `perspective(1800px) translateZ(${z}px) rotateX(${rx}deg)`,
        filter: `blur(${blur}px)`,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

/* ─────────────── chrome objects (pure SVG, no 3D library needed) ─────────────── */
const ChromeDefs: React.FC<{ id: string }> = ({ id }) => (
  <defs>
    <linearGradient id={`${id}-m`} x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#FFFFFF" />
      <stop offset="0.22" stopColor="#B9BEC5" />
      <stop offset="0.45" stopColor="#F4F5F7" />
      <stop offset="0.62" stopColor="#6E747C" />
      <stop offset="0.8" stopColor="#E6E8EB" />
      <stop offset="1" stopColor="#8A9098" />
    </linearGradient>
    <radialGradient id={`${id}-s`} cx="0.34" cy="0.3" r="0.75">
      <stop offset="0" stopColor="#FFFFFF" />
      <stop offset="0.25" stopColor="#E9EBEE" />
      <stop offset="0.55" stopColor="#9DA3AB" />
      <stop offset="0.8" stopColor="#4D535B" />
      <stop offset="1" stopColor="#C8CCD1" />
    </radialGradient>
  </defs>
);

export const ChromeSphere: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100" style={{ overflow: "visible" }}>
    <ChromeDefs id="cs" />
    <ellipse cx="52" cy="104" rx="34" ry="6" fill="rgba(17,17,17,0.18)" />
    <circle cx="50" cy="50" r="46" fill="url(#cs-s)" />
    <path d="M14 58 Q50 72 86 58" stroke="rgba(255,255,255,0.55)" strokeWidth="3" fill="none" />
    <ellipse cx="34" cy="28" rx="13" ry="8" fill="rgba(255,255,255,0.9)" transform="rotate(-30 34 28)" />
  </svg>
);

export const ChromeRing: React.FC<{ size: number; spin: number }> = ({ size, spin }) => (
  <div style={{ width: size, height: size, transform: `perspective(900px) rotateX(64deg) rotateZ(${spin}deg)` }}>
    <svg width={size} height={size} viewBox="0 0 100 100">
      <ChromeDefs id="cr" />
      <circle cx="50" cy="50" r="38" fill="none" stroke="url(#cr-m)" strokeWidth="16" />
      <circle cx="50" cy="50" r="38" fill="none" stroke="rgba(255,255,255,0.6)" strokeWidth="2" strokeDasharray="30 210" />
    </svg>
  </div>
);

export const ChromePill: React.FC<{ w: number; h: number }> = ({ w, h }) => (
  <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`}>
    <ChromeDefs id="cp" />
    <rect x="0" y="0" width={w} height={h} rx={h / 2} fill="url(#cp-m)" />
    <rect x={h * 0.3} y={h * 0.16} width={w - h * 0.6} height={h * 0.18} rx={h * 0.09} fill="rgba(255,255,255,0.75)" />
  </svg>
);

/** Three chrome objects float at the edges with parallax; they move between scenes so the frame never feels static. */
export const Floaters: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / 30;
  const bob = (k: number, a: number) => Math.sin(t * 0.9 + k) * a;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", right: -70 + bob(1, 14), top: 150 + bob(2, 26), filter: "blur(1.5px)" }}>
        <ChromeSphere size={250} />
      </div>
      <div style={{ position: "absolute", left: -90 + bob(3, 18), bottom: 380 + bob(4, 22), filter: "blur(3px)", opacity: 0.95 }}>
        <ChromeRing size={300} spin={t * 40} />
      </div>
      <div style={{ position: "absolute", left: 70 + bob(5, 10), top: 110 + bob(6, 16), transform: `rotate(${-24 + bob(7, 6)}deg)`, filter: "blur(4px)", opacity: 0.85 }}>
        <ChromePill w={170} h={64} />
      </div>
    </AbsoluteFill>
  );
};

/** Particles that burst out from a point at frame `at`. */
export const Burst: React.FC<{ at: number; x: number; y: number; count?: number; spread?: number; colors?: string[] }> = ({
  at,
  x,
  y,
  count = 16,
  spread = 260,
  colors = [C.hot, C.marker, C.ink, "#FFFFFF"],
}) => {
  const f = useCurrentFrame();
  const t = f - at;
  if (t < 0 || t > 26) return null;
  const p = ez(t, 0, 22);
  return (
    <>
      {Array.from({ length: count }, (_, i) => {
        const ang = (i / count) * Math.PI * 2 + (i % 3) * 0.3;
        const dist = spread * (0.55 + ((i * 37) % 10) / 22) * p;
        const s = (1 - p) * (10 + (i % 4) * 5);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x + Math.cos(ang) * dist - s / 2,
              top: y + Math.sin(ang) * dist + p * p * 60 - s / 2,
              width: s,
              height: i % 2 ? s : s * 0.45,
              borderRadius: i % 2 ? s : 2,
              background: colors[i % colors.length],
              transform: `rotate(${i * 40 + t * 12}deg)`,
              boxShadow: colors[i % colors.length] === "#FFFFFF" ? "0 0 0 2px rgba(17,17,17,0.15)" : "none",
            }}
          />
        );
      })}
    </>
  );
};

/** An expanding ring at frame `at`. */
export const Shock: React.FC<{ at: number; x: number; y: number; color?: string; size?: number }> = ({ at, x, y, color = C.hot, size = 520 }) => {
  const f = useCurrentFrame();
  const t = f - at;
  if (t < 0 || t > 18) return null;
  const p = ez(t, 0, 16);
  const r = size * p;
  return (
    <div
      style={{
        position: "absolute",
        left: x - r / 2,
        top: y - r / 2,
        width: r,
        height: r,
        borderRadius: "50%",
        border: `${Math.max(1, 16 * (1 - p))}px solid ${color}`,
        opacity: 1 - p,
      }}
    />
  );
};
