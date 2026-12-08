# Complete process — free motion graphics reel (Antigravity + is template)

Kharcha: ₹0. Na Premiere Pro, na After Effects, na paid AI plan.

## Ek baar ka setup (10 minute)

1. **Node.js** install karo (version 22 ya naya): https://nodejs.org
2. **Google Antigravity** install karo (free AI agent): https://antigravity.google — Google account se sign in.
3. Ye zip **unzip** karo, jaise `Documents\free-motion-reel-template`.

## Prompt 1 — template kholo aur taiyaar karo

Antigravity mein **File → Open Folder** se unzip kiya hua folder kholo (Trust pe click karo). Agent chat mein paste karo:

```
Is folder mein ek Remotion reel template hai. README.md padho
aur npm install chalao. Kuch mat badlo.
```

Agent jo command chalane ki permission maange, **Accept** karo.

## Prompt 2 — apni reel banao

```
Mere topic par src/reel.json dobara likho: "<apna topic>".
6 scenes, total 25–35 second. Har scene mein ek hi idea, short text,
ek word ko *star* se highlight karo. Phir npm run render chalao.
```

Reel yahan milegi: `out/reel.mp4` (1080×1920, 30 fps). Pehli baar render mein 5–7 minute lag sakte hain.

## Kuch theek na lage to

```
out/reel.mp4 dekho. Scene <number> mein <kya galat hai>. Sirf src/reel.json
badlo, template ki files mat chhedo. Phir dobara render karo.
```

Apne brand ke colours: `PROMPTS.md` ka prompt 3.

## Tips

- Ek scene = ek idea, 2–4 second.
- Neeche ke 300 px khaali rakho (Instagram ke buttons wahan aate hain).
- Music daalna ho to sirf wahi jiske rights tumhare paas hain.

Aise aur free AI tools ke liye follow karo: @dhirenexplains
