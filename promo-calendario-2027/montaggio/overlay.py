import json,sys,piano,html
FONT="@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,900;1,700&family=Barlow:wght@500;600;700;800&display=swap');*{margin:0;padding:0;box-sizing:border-box}"
def h(x): return html.escape(x)
pages=[]
# 16:9 overlays
for v,gap,shots,sub,cart in piano.O:
    c=''
    if cart: c=f'<div class=cart><div class=t>{h(cart[0])}</div><div class=s>{h(cart[1])}</div></div>'
    for suf,cc,lg in (('',c,'<img class=logo src=logo.png>'),('_p','','')):
      pages.append((f'o_{v}{suf}.png',1920,1080,f'''<style>{FONT}body{{width:1920px;height:1080px;background:transparent;font-family:Barlow;position:relative}}
.logo{{position:absolute;top:40px;right:48px;width:150px;background:#fff;border-radius:16px;padding:9px 12px}}
.cart{{position:absolute;left:64px;top:60px;background:rgba(15,68,25,.92);border-left:10px solid #FFD600;padding:22px 34px;border-radius:6px}}
.cart .t{{font-family:'Playfair Display';font-weight:900;font-size:64px;color:#FFD600;line-height:1}}.cart .s{{color:#fff;font-size:32px;font-weight:600;margin-top:8px}}
.sub{{position:absolute;left:50%;transform:translateX(-50%);bottom:56px;max-width:1560px;background:rgba(10,40,16,.82);color:#fff;font-weight:600;font-size:40px;line-height:1.28;padding:16px 34px;border-radius:12px;text-align:center}}
</style>{lg}{cc}<div class=sub>{h(sub)}</div>'''))
# end card 16:9
pages.append(('fine_o.png',1920,1080,f'''<style>{FONT}body{{width:1920px;height:1080px;background:radial-gradient(circle at 70% 30%,#1A6B2A,#0F4419 70%);font-family:Barlow;color:#fff;position:relative}}
.logo{{position:absolute;top:70px;left:120px;width:230px;background:#fff;border-radius:22px;padding:14px 18px}}
h1{{position:absolute;left:120px;top:290px;font-family:'Playfair Display';font-weight:900;font-size:104px;line-height:1.05}} h1 em{{color:#FFD600;font-style:italic;font-weight:700}}
.s{{position:absolute;left:120px;top:560px;font-size:44px;font-weight:600;color:#e6f1e8}}
.pill{{position:absolute;left:120px;top:680px;background:#FFD600;color:#0F4419;font-weight:800;font-size:44px;padding:20px 42px;border-radius:70px}}
.f{{position:absolute;left:120px;bottom:70px;font-size:34px;color:#cfe3d2}}.f b{{color:#fff}}
.nastro{{position:absolute;top:0;right:160px;width:90px;height:230px;background:#C0392B;clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}}
</style><div class=nastro></div><img class=logo src=logo.png><h1>I diritti si conoscono.<br><em>E si difendono insieme.</em></h1>
<div class=s>Buone feste dalla CISL FP Padova Rovigo</div><div class=pill>Il calendario te lo porta il tuo delegato</div>
<div class=f><b>CISL FP Padova Rovigo</b> · fp.padova.rovigo@cisl.it</div>'''))
# reel overlays: opaque bands with panel hole at y 420..1500
for v,gap,shots,sub,cart in piano.R:
    pages.append((f'r_{v}.png',1080,1920,f'''<style>{FONT}body{{width:1080px;height:1920px;background:transparent;font-family:Barlow;color:#fff;position:relative}}
.top{{position:absolute;left:0;right:0;top:0;height:420px;background:#0F4419;padding:90px 60px 0}}
.k{{font-weight:700;letter-spacing:.14em;font-size:26px;color:#FFD600;text-transform:uppercase}}
.t{{font-family:'Playfair Display';font-weight:900;font-size:92px;line-height:1;margin-top:18px}}.s{{font-size:40px;font-weight:600;color:#e6f1e8;margin-top:12px}}
.logo{{position:absolute;top:80px;right:56px;width:150px;background:#fff;border-radius:16px;padding:9px 12px}}
.bot{{position:absolute;left:0;right:0;top:1500px;bottom:0;background:#0F4419;padding:44px 60px 0;text-align:center}}
.sub{{font-size:44px;font-weight:600;line-height:1.25;min-height:170px;display:flex;align-items:center;justify-content:center}}
.pill{{display:inline-block;margin-top:26px;background:#FFD600;color:#0F4419;font-weight:800;font-size:36px;padding:16px 36px;border-radius:60px}}
.bar{{position:absolute;left:0;right:0;top:1494px;height:8px;background:#FFD600}}
</style><div class=top><div class=k>Calendario dei diritti 2027</div><div class=t>{h(cart[0])}</div><div class=s>{h(cart[1])}</div></div><img class=logo src=logo.png>
<div class=bar></div><div class=bot><div class=sub>{h(sub)}</div><div class=pill>Te lo porta il tuo delegato</div></div>'''))
pages.append(('fine_r.png',1080,1920,f'''<style>{FONT}body{{width:1080px;height:1920px;background:radial-gradient(circle at 70% 25%,#1A6B2A,#0F4419 70%);font-family:Barlow;color:#fff;position:relative;text-align:center}}
.logo{{width:260px;background:#fff;border-radius:24px;padding:14px 18px;margin:300px auto 0;display:block}}
h1{{font-family:'Playfair Display';font-weight:900;font-size:96px;line-height:1.05;margin-top:110px}} h1 em{{color:#FFD600;font-style:italic;font-weight:700}}
.s{{font-size:44px;font-weight:600;color:#e6f1e8;margin-top:60px}}
.pill{{display:inline-block;margin-top:70px;background:#FFD600;color:#0F4419;font-weight:800;font-size:42px;padding:20px 40px;border-radius:70px}}
.f{{position:absolute;left:0;right:0;bottom:120px;font-size:34px;color:#cfe3d2}}
</style><img class=logo src=logo.png><h1>I diritti<br>si conoscono.<br><em>E si difendono<br>insieme.</em></h1><div class=s>Buone feste dalla<br>CISL FP Padova Rovigo</div>
<div class=pill>Chiedilo al tuo delegato</div><div class=f>fp.padova.rovigo@cisl.it</div>'''))
for n,w,hh,body in pages:
    open(n.replace('.png','.html'),'w').write('<html><head><meta charset=utf-8></head><body>'+body+'</body></html>')
json.dump([[n,w,hh] for n,w,hh,_ in pages],open('ov.json','w'))
