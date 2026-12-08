#!/usr/bin/env python3
"""
Puppet Motion Studio — Sacred Reverence & "Safed Noor" Filter Guard
Prevents any disrespect (behurmati) toward Prophets (Nabi/Paigambar/Messenger),
their Wives (Azwaj-e-Mutahharat), or their Sacred Family (Ahl al-Bayt), and ensures
their physical bodies are completely covered with Pure White Noor (Safed Noor)
whenever they are named or depicted.

Subcommands:
  audit-script <file>   Scan .srt, .words.json, .txt, .md, or .js for sacred names,
                        emit exact millisecond/60fps Safed Noor windows & check tone/honorifics.
  audit-project <dir>   Audit an entire video project directory for Safed Noor compliance,
                        forbidden human silhouettes/faces/rods/crimson/invert flashes, and tone.
"""
import argparse
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Multilingual Sacred Entity Patterns (English, Hinglish, Hindi, Arabic)
# ---------------------------------------------------------------------------
SACRED_ENTITY_SPECS = [
    # Generic titles (Prophets / Messengers / Wives / Ahl al-Bayt)
    ("Title/Nabi-Paigambar", re.compile(
        r"\b(?:nabi|paigambar|paighambar|paygambar|pegambar|rasool|rasul|prophet|messenger|"
        r"paigambaron|ambiya|anbiya|nabuwat|risalat)\b", re.I)),
    ("Title/Family-Wives", re.compile(
        r"\b(?:azwaj(?:-e-mutahharat)?|ummahat[- ]?ul[- ]?momineen|ahl[- ]?(?:e|al)[- ]?bayt|"
        r"ahlul[- ]?bayt|ahle[- ]?bait|khandan[- ]?e[- ]?nabuwat|nabi\s+ki\s+biwi|"
        r"prophet(?:'s)?\s+(?:wife|wives|family))\b", re.I)),
    ("Title/Hindi", re.compile(r"(?:नबी|पैगंबर|पैग़ंबर|पैग़म्बर|रसूल|अंबिया|अहले\s*बैत)")),
    ("Title/Arabic", re.compile(r"(?:النبي|نبي|الرسول|رسول|الأنبياء|أهل البيت)")),

    # Named Prophets (AS / ﷺ) — avoiding common English false positives (job, lot, hud acronym, eve)
    ("Prophet/Adam", re.compile(r"\b(?:hazrat|prophet|nabi|paigambar|baba)?\s*adam\b(?!\s+(?:smith|sandler|driver|levine))", re.I)),
    ("Prophet/Sheeth-Idris-Nuh-Salih", re.compile(
        r"\b(?:sheeth|shis|idris|nuh|nooh|salih|saleh|ibrahim|abraham|ismail|ishmael|"
        r"ishaq|isaac|yaqub|jacob|yusuf|yousuf|joseph|ayub|ayyub|shuaib|musa|moses|"
        r"harun|haroon|aaron|dhul[- ]?kifl|zul[- ]?kifl|dawud|dawood|david|"
        r"sulaiman|suleman|solomon|ilyas|elijah|al[- ]?yasa|yunus|jonah|"
        r"zakariya|yahya|khidr|khizr)\b", re.I)),
    ("Prophet/Hud-Lut-Isa-Context", re.compile(
        r"\b(?:hazrat|prophet|nabi|paigambar|paighambar|masih|messiah)\s+(?:hud|hood|lut|loot|lot|isa|jesus|job)\b|"
        r"\b(?:hud|lut|loot|isa)\s*\(\s*a\.?s\.?\s*\)|"
        r"\bqaum[- ]e[- ](?:hud|lut)\b|\bisa\s+(?:ibn|bin)\s+maryam\b|\bjesus\s+(?:pbuh|as)\b", re.I)),
    ("Prophet/Muhammad", re.compile(
        r"\b(?:muhammad|mohammad|mohammed|rasoolallah|rasulullah|nabi[- ]e[- ]kareem)\b|"
        r"\b(?:hazrat|prophet|nabi|paigambar)\s+(?:ahmad|mustafa)\b|"
        r"ﷺ", re.I)),
    ("Prophet/Hindi", re.compile(
        r"(?:आदम|शीस|इदरीस|नूह|हूद|सालेह|इब्राहीम|लूत|इस्माईल|इसहाक़|याक़ूब|यूसुफ|यूसुफ़|"
        r"अय्यूब|शुऐब|मूसा|हारून|दाऊद|सुलेमान|इलियास|यूनुस|ज़करिया|यहया|ईसा|मुहम्मद|मोहम्मद|मुस्तफा)")),
    ("Prophet/Arabic", re.compile(
        r"(?:آدم|نوح|إبراهيم|إسماعيل|إسحاق|يعقوب|يوسف|أيوب|موسى|هارون|داود|سليمان|يونس|زكريا|يحيى|عيسى|محمد)")),

    # Wives of Prophets & Sacred Family (AS / RA)
    ("Wife/Bibi-Hawwa", re.compile(
        r"\bhawwa\b|\b(?:bibi|hazrat|syeda)\s+hawa\b|\badam\s+(?:and|aur|&)\s+hawa\b|\bhawa\s*\(\s*a\.?s\.?\s*\)|हव्वा|حواء", re.I)),
    ("Wife/Honored", re.compile(
        r"\b(?:khadijah?|aisha|ayesha|hajirah?|hajra|asiya|aasiya|hafsa|safiyyah?|mariyah?|umm\s+salamah?)\b|"
        r"\b(?:bibi|hazrat|syeda|lady)\s+(?:sarah?|hajar|zainab)\b|\b(?:sarah?|hajar)\s*\(\s*(?:a\.?s\.?|r\.?a\.?)\s*\)|"
        r"(?:बीबी\s*सारा|हाजरा|आसिया|खदीजा|आयशा|हफ्सा|सफिया|ख़दीजा|خديجة|عائشة)", re.I)),
    ("Family/Ahl-al-Bayt", re.compile(
        r"\b(?:fatimah?|maryam)\b|"
        r"\b(?:hazrat|bibi|maula|imam|syeda)\s+(?:ali|hasan|hassan|huss?ain|husayn|abbas|zainab)\b|"
        r"\b(?:ali|hasan|huss?ain)\s*\(\s*(?:r\.?a\.?|a\.?s\.?)\s*\)|"
        r"(?:फ़ातिमा|फातिमा|मरयम|इमाम\s*हसन|इमाम\s*हुसैन|हज़रत\s*अली|فاطمة|مريم)", re.I)),
]

SPECIFIC_HONORIFIC_TARGET_RE = re.compile(
    r"\b(?:adam|idris|nuh|nooh|salih|ibrahim|ismail|ishaq|yaqub|yusuf|ayub|shuaib|musa|"
    r"harun|dawud|sulaiman|ilyas|yunus|zakariya|yahya|muhammad|mohammad|mohammed|"
    r"hawwa|khadijah?|aisha|ayesha|hajirah?|asiya|fatimah?|maryam)\b",
    re.I,
)
HONORIFIC_PRESENT_RE = re.compile(
    r"(?:\(\s*(?:a\.?s\.?|r\.?a\.?)\s*\)|ﷺ|pbuh|\bhazrat\b|\bbibi\b|\bprophet\b|\bnabi\b|"
    r"\bpaigambar\b|\brasool\b|\bimam\b|\bmaula\b|\bsyeda\b|हज़रत|बीबी|अ\.स\.|रज़ि)",
    re.I,
)

DISRESPECTFUL_WORDS_RE = re.compile(
    r"\b(?:idiot|stupid|dumb|moron|loser|fraud|scam|scammer|cringe|roast|roasted|"
    r"bewakoof|bakwas|ganda|gandi|pagal|jhoota|jhooti|villain|meme|funny|comedy|joke|clown)\b",
    re.I,
)

FORBIDDEN_HUMAN_ASSETS = (
    "human_elder_wise.png",
    "human_female_hijab.png",
    "human_female_walking.png",
    "human_female_dua.png",
    "human_family_group.png",
    "human_male_standing.png",
    "human_male_walking.png",
    "human_male_pointing.png",
    "human_male_thinking.png",
    "human_male_raising_hands.png",
    "human_kneeling_prayer.png",
    "human_scholar_reading.png",
    "human_child.png",
)

SAFED_NOOR_MARKERS = (
    "SAFED_NOOR",
    "drawSafedNoor",
    "coverWithSafedNoor",
    "safed_noor_veil.js",
    "noor_prophet_veil_white",
    "noor_family_halo_white",
)


def detect_sacred_entities(text: str) -> list[str]:
    if not text:
        return []
    hits = []
    for label, pat in SACRED_ENTITY_SPECS:
        if pat.search(text):
            hits.append(label)
    return hits


def parse_srt_cues(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8", errors="ignore").strip()
    blocks = re.split(r"\r?\n\r?\n+", raw)
    cues = []

    def ts_ms(ts: str) -> int:
        m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)", ts.strip())
        if not m:
            return 0
        h, mi, s, ms = (int(x) for x in m.groups())
        return ((h * 3600) + (mi * 60) + s) * 1000 + ms

    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        cid = int(lines[0]) if lines[0].isdigit() else len(cues) + 1
        a, b = lines[1].split("-->", 1)
        cues.append({
            "id": cid,
            "start_ms": ts_ms(a),
            "end_ms": ts_ms(b),
            "text": " ".join(lines[2:]),
        })
    return cues


def load_cues_from_file(path: Path) -> list[dict]:
    suf = path.suffix.lower()
    if suf == ".srt":
        return parse_srt_cues(path)
    if suf == ".json":
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return []
        if isinstance(data, dict) and isinstance(data.get("segments"), list):
            return [
                {
                    "id": seg.get("id", i + 1),
                    "start_ms": seg.get("start_ms", 0),
                    "end_ms": seg.get("end_ms", 0),
                    "text": seg.get("text", ""),
                }
                for i, seg in enumerate(data["segments"])
            ]
        if isinstance(data, dict) and "hook_text" in data:
            return [{
                "id": 1,
                "start_ms": 0,
                "end_ms": data.get("duration_ms", 0),
                "text": data.get("hook_text", ""),
            }]
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    return [{"id": i + 1, "start_ms": None, "end_ms": None, "text": ln} for i, ln in enumerate(lines) if ln.strip()]


def audit_cues(cues: list[dict], source_label: str) -> dict:
    noor_windows = []
    errors = []
    warnings = []

    for cue in cues:
        txt = cue.get("text", "")
        matched = detect_sacred_entities(txt)
        if not matched:
            continue

        s_ms = cue.get("start_ms")
        e_ms = cue.get("end_ms")
        win = {
            "source": source_label,
            "id": cue.get("id"),
            "start_ms": s_ms,
            "end_ms": e_ms,
            "frame60_start": round(s_ms * 0.06) if s_ms is not None else None,
            "frame60_end": round(e_ms * 0.06) if e_ms is not None else None,
            "matched": matched,
            "text": txt.strip(),
        }
        noor_windows.append(win)

        bad = DISRESPECTFUL_WORDS_RE.findall(txt)
        if bad:
            errors.append(
                f"{source_label} cue #{cue.get('id')}: Disrespectful/slang term(s) {bad} near sacred reference in: {txt!r}"
            )
        if SPECIFIC_HONORIFIC_TARGET_RE.search(txt) and not HONORIFIC_PRESENT_RE.search(txt):
            warnings.append(
                f"{source_label} cue #{cue.get('id')}: Consider adding honorific ((AS)/(RA)/ﷺ/Hazrat/Bibi) in: {txt.strip()!r}"
            )

    return {
        "noor_windows": noor_windows,
        "errors": errors,
        "warnings": warnings,
    }


def cmd_audit_script(args) -> int:
    path = Path(args.file).expanduser().resolve()
    if not path.exists():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 2
    cues = load_cues_from_file(path)
    res = audit_cues(cues, path.name)
    status = "FAIL" if res["errors"] else "PASS"
    report = {
        "status": status,
        "file": str(path),
        "sacred_mentions": len(res["noor_windows"]),
        "safed_noor_required": len(res["noor_windows"]) > 0,
        "noor_required_windows": res["noor_windows"],
        "errors": res["errors"],
        "warnings": res["warnings"],
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"[{status}] Sacred Reverence & Safed Noor Script Audit: {path.name}")
        print(f"  Sacred references found: {report['sacred_mentions']} | Safed Noor required: {report['safed_noor_required']}")
        for w in res["noor_windows"]:
            ts = f"{w['start_ms']}..{w['end_ms']}ms (f60 {w['frame60_start']}..{w['frame60_end']})" if w["start_ms"] is not None else f"line {w['id']}"
            print(f"  * [{ts}] {', '.join(w['matched'])} -> {w['text'][:90]}")
        for err in res["errors"]:
            print(f"  ERROR: {err}")
        for warn in res["warnings"]:
            print(f"  WARN: {warn}")
    return 1 if status == "FAIL" else 0


def cmd_audit_project(args) -> int:
    root = Path(args.dir).expanduser().resolve()
    if not root.exists():
        print(f"ERROR: Directory not found: {root}", file=sys.stderr)
        return 2

    skip_names = {"safed_noor_veil.js", "noor_respect_guard.py", "srt_preintro.py"}
    skip_dirs = {"node_modules", ".git", "__pycache__", ".venv"}

    files = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in skip_dirs for part in p.parts):
            continue
        if p.name in skip_names:
            continue
        if p.suffix.lower() in {".srt", ".json", ".txt", ".js", ".ts", ".tsx", ".html"}:
            files.append(p)

    all_noor_windows = []
    errors = []
    warnings = []
    has_safed_noor_code = False

    # Patterns that represent unmasked physical/silhouetted human rendering of sacred figures
    unmasked_puppet_re = re.compile(r"\b(?:adamPuppet|hawwaPuppet|prophetPuppet|rasoolPuppet|nabiPuppet)\b")
    invert_strobe_re = re.compile(r"invert\(\s*1\s*\)|invert_2f_strobe")
    skin_face_re = re.compile(r"#E8C59E|gildedMiniatureFigure|wcPaintedRobedPerson|carveFigure")

    for p in sorted(files):
        rel = str(p.relative_to(root))
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if any(marker in txt for marker in SAFED_NOOR_MARKERS):
            has_safed_noor_code = True

        # Audit narrative/caption/SRT files & JSON specs
        if p.suffix.lower() in {".srt", ".txt", ".json"}:
            cues = load_cues_from_file(p)
            res = audit_cues(cues, rel)
            all_noor_windows.extend(res["noor_windows"])
            errors.extend(res["errors"])
            warnings.extend(res["warnings"])

            # Check preintro_spec.json for unsafe strobe on sacred text
            if p.name.endswith(".spec.json"):
                try:
                    spec = json.loads(txt)
                    hook_txt = spec.get("hook_text", "")
                    if detect_sacred_entities(hook_txt):
                        flashes = [h.get("flash") for h in spec.get("ekta_kapoor_hits", [])]
                        if "invert_2f_strobe" in flashes or "crimson_red" in flashes:
                            errors.append(
                                f"{rel}: Pre-intro hook mentions sacred figure ({hook_txt!r}) but uses unsafe flash {flashes}. Regenerate via srt_preintro.py cut."
                            )
                except Exception:
                    pass

        # Audit JS/HTML/TSX scene code
        if p.suffix.lower() in {".js", ".ts", ".tsx", ".html"}:
            lines = txt.splitlines()
            for idx, ln in enumerate(lines, start=1):
                if detect_sacred_entities(ln):
                    all_noor_windows.append({
                        "source": rel,
                        "id": idx,
                        "start_ms": None,
                        "end_ms": None,
                        "frame60_start": None,
                        "frame60_end": None,
                        "matched": detect_sacred_entities(ln),
                        "text": ln.strip()[:120],
                    })
                    bad = DISRESPECTFUL_WORDS_RE.findall(ln)
                    if bad:
                        errors.append(f"{rel}:{idx}: Disrespectful word(s) {bad} near sacred reference.")

                if unmasked_puppet_re.search(ln) and "drawSafedNoor" not in txt:
                    errors.append(
                        f"{rel}:{idx}: Unmasked sacred puppet function ({ln.strip()[:70]}) detected without Safed Noor concealment."
                    )

                for asset in FORBIDDEN_HUMAN_ASSETS:
                    if asset in ln:
                        warnings.append(
                            f"{rel}:{idx}: References {asset}. Confirm it is ONLY used for ordinary people/antagonists, NEVER for a Prophet, Wife, or Ahl al-Bayt (use noor_prophet_veil_white.png / noor_family_halo_white.png instead)."
                        )

    sacred_present = len(all_noor_windows) > 0
    if sacred_present and not has_safed_noor_code:
        errors.append(
            "CRITICAL: Sacred names (Prophet/Nabi/Paigambar/Wife/Family) appear in project, "
            "but NO Safed Noor implementation (safed_noor_veil.js / drawSafedNoor / noor_prophet_veil_white.png) was found!"
        )

    if sacred_present:
        for p in sorted(files):
            if p.suffix.lower() in {".js", ".ts", ".tsx", ".html"}:
                rel = str(p.relative_to(root))
                txt = p.read_text(encoding="utf-8", errors="ignore")
                if skin_face_re.search(txt) and "drawSafedNoor" not in txt:
                    errors.append(
                        f"{rel}: Draws painted/carved human faces/skin (#E8C59E / miniature/watercolor figure) in a sacred-story project without Safed Noor."
                    )
                if invert_strobe_re.search(txt) and "sacred_reverence_mode" not in txt:
                    warnings.append(
                        f"{rel}: Contains negative invert(1) strobe — ensure it NEVER triggers on a Prophet/Wife/Family scene or name."
                    )

    status = "FAIL" if errors else "PASS"
    report = {
        "status": status,
        "project": str(root),
        "sacred_mentions": len(all_noor_windows),
        "safed_noor_implemented": has_safed_noor_code,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"[{status}] Sacred Reverence & Safed Noor Project Audit: {root.name}")
        print(f"  Sacred mentions: {len(all_noor_windows)} | Safed Noor active in code/assets: {has_safed_noor_code}")
        for err in errors:
            print(f"  FAIL: {err}")
        for warn in warnings:
            print(f"  WARN: {warn}")
    return 1 if status == "FAIL" else 0


def main():
    parser = argparse.ArgumentParser(description="Sacred Reverence & Safed Noor Filter Audit Gate")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("audit-script", help="Audit .srt, .words.json, or script text for sacred names and respect rules")
    p1.add_argument("file")
    p1.add_argument("--json", action="store_true")

    p2 = sub.add_parser("audit-project", help="Audit an entire video project directory for Safed Noor compliance")
    p2.add_argument("dir")
    p2.add_argument("--json", action="store_true")

    args = parser.parse_args()
    if args.cmd == "audit-script":
        sys.exit(cmd_audit_script(args))
    elif args.cmd == "audit-project":
        sys.exit(cmd_audit_project(args))


if __name__ == "__main__":
    main()
