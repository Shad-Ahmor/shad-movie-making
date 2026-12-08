# 3 ready prompts (paste into Antigravity, Claude Code or Cursor)

Open this template folder in your AI agent first.

## 1. New reel from a topic

```
Is folder mein ek Remotion reel template hai. README.md padho.
Mere topic par src/reel.json dobara likho: "<apna topic>".
6 scenes, total 25–35 second. Har scene mein ek hi idea, short text,
ek word ko *star* se highlight karo. Phir npm run render chalao.
```

## 2. Fix what looks off

```
out/reel.mp4 dekho (ya npm run preview). Scene <number> mein <kya galat hai,
jaise text overlap / bahut lamba / tez hai>. Sirf src/reel.json badlo,
template ki files mat chhedo. Phir dobara render karo.
```

## 3. Your brand look

```
src/theme.ts mein colours mere brand ke hisaab se badlo:
background <colour>, highlighter <colour>, accent <colour>.
Text readable rehna chahiye. Ek still render karke dikhao:
npm run still
```
