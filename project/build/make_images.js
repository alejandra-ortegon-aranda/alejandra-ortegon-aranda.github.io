// Renders the share cards (1200x630) and the apple touch icon with the site's own fonts.
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const A=path.join(__dirname,'assets');const font=f=>'file://'+path.join(A,'fonts',f);
const css=`@font-face{font-family:IS;src:url(${font('instrument-serif-latin-400-normal.woff2')})}@font-face{font-family:SA;src:url(${font('instrument-sans-latin-700-normal.woff2')});font-weight:700}
body{margin:0}`;
const scene=fs.readFileSync(path.join(__dirname,'scene.svg'),'utf8');
const card=(h,tw,line)=>`<html><head><style>${css}
.c{width:1200px;height:630px;position:relative;overflow:hidden;background:#9fd0c6}
.s{position:absolute;inset:0}.s svg{width:100%;height:100%}
.p{position:absolute;left:56px;top:56px;width:700px;background:#fff;border-radius:22px;padding:44px 48px}
h1{font:400 62px/1.02 IS;margin:0;color:#1b1b1a;letter-spacing:-.5px}.t{font:400 32px/1.1 IS;color:#4f4d48;margin-top:12px}
.n{display:flex;align-items:center;gap:14px;margin-top:30px;font:700 24px SA;color:#1b1b1a}.m{width:48px;height:48px;border-radius:50%;background:#1d6b58;color:#fff;display:grid;place-items:center;font:400 24px IS}
.l{font:700 20px SA;color:#1d6b58;margin-top:6px}</style></head><body><div class="c"><div class="s">${scene}</div><div class="p"><h1>${h}</h1><div class="t">${tw}</div><div class="n"><span class="m">AO</span>Alejandra Ortegon Aranda</div><div class="l">${line}</div></div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [lang,h,tw,line] of [['en','Clear answers about living, owning and investing in Sarasota.','Respuestas claras, también en español.','Free guides · English and Spanish'],['es','Respuestas claras para vivir, comprar e invertir en Sarasota.','Clear answers, in English too.','Guías gratis · Español e inglés']]){
 await p.setContent(card(h,tw,line));await p.waitForTimeout(300);await p.screenshot({path:path.join(A,`og-${lang}.png`)});}
await p.setViewportSize({width:180,height:180});
await p.setContent(`<html><head><style>${css}</style></head><body><div style="width:180px;height:180px;background:#1d6b58;display:grid;place-items:center;position:relative"><span style="font:400 84px/1 IS;color:#fff;margin-top:-10px">AO</span><span style="position:absolute;left:30px;right:30px;bottom:34px;height:12px;background:#e9772f"></span></div></body></html>`);
await p.waitForTimeout(200);await p.screenshot({path:path.join(__dirname,'static','apple-touch-icon.png')});await b.close();})();
