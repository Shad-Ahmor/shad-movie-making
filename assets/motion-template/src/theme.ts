import { loadFont as loadDisplay } from "@remotion/google-fonts/BricolageGrotesque";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";
import { loadFont as loadRupee } from "@remotion/google-fonts/Mukta";

// Change these five colours to make the template yours.
export const C = {
  bg: "#F2EFE7", // canvas
  ink: "#111111", // main text
  soft: "#77726A", // secondary text
  card: "#FFFFFF", // UI cards
  marker: "#D9FF3F", // highlighter behind the bold word
  hot: "#FF3B2F", // stamps, strikes, the ✕
  ok: "#16A34A", // ticks
  side: "#CFC7B8", // the 3D side of letters and cards
};

const display = loadDisplay("normal", { weights: ["500", "700", "800"], subsets: ["latin", "latin-ext"] }).fontFamily;
const mono = loadMono("normal", { weights: ["500", "700"], subsets: ["latin"] }).fontFamily;
// Mukta carries the ₹ sign; the browser uses it only for glyphs the display font lacks.
const rupee = loadRupee("normal", { weights: ["500", "800"], subsets: ["latin", "devanagari"] }).fontFamily;

export const F = {
  display: `${display}, ${rupee}, sans-serif`,
  mono: `${mono}, ${rupee}, monospace`,
};

export const shadow = "0 2px 0 rgba(17,17,17,0.06), 0 18px 40px -12px rgba(17,17,17,0.22)";

/** A card with real thickness: stacked edge layers + a soft floor shadow. */
export const slab = (depth = 12) =>
  Array.from({ length: depth }, (_, i) => `0 ${i + 1}px 0 ${i === depth - 1 ? "#BDB4A3" : "#DCD5C8"}`).join(", ") +
  `, 0 ${depth + 30}px 60px -18px rgba(17,17,17,0.35)`;

/** 3D block letters: stacked text-shadows toward the bottom-right. */
export const extrude = (depth = 10, color = "#CFC7B8") =>
  Array.from({ length: depth }, (_, i) => `${(i + 1) * 0.7}px ${i + 1}px 0 ${color}`).join(", ") +
  `, ${depth}px ${depth + 18}px 30px rgba(17,17,17,0.28)`;
