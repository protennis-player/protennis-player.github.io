from pathlib import Path
from html import escape

out = Path(__file__).parent
items = [
    ('01-serve-chain.svg','SERVE / KINETIC CHAIN','GROUND → TORSO → RACQUET','serve'),
    ('02-serve-top5.svg','ELITE SERVES / VARIABILITY','HEIGHT • SPIN • RHYTHM','serve'),
    ('03-forehand-top5.svg','FOREHAND / PACE + SPIN','LOAD → LAG → CONTACT','forehand'),
    ('04-two-handed-bh.svg','TWO-HANDED BACKHAND','UNIT TURN → DRIVE','backhand'),
    ('05-one-handed-bh.svg','ONE-HANDED BACKHAND','COIL → EXTEND → RECOVER','onehand'),
    ('06-return-of-serve.svg','RETURN OF SERVE','READ → SPLIT → REDIRECT','return'),
    ('07-volley-net-play.svg','VOLLEY / NET PLAY','STRUCTURE OVER SWING','volley'),
    ('08-overhead-footwork.svg','OVERHEAD / LOB RECOVERY','TURN → TRACK → STRIKE','overhead'),
]
colors = {'serve':'#65e6c3','forehand':'#ffcf70','backhand':'#8fc7ff','onehand':'#e8a7ff','return':'#ff9f88','volley':'#a4e77d','overhead':'#f59db4'}
for name, title, subtitle, kind in items:
    accent = colors[kind]
    # Minimal, original vector study: not a likeness of a real player.
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)} biomechanics study illustration</desc>
<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#101823"/><stop offset="1" stop-color="#1b2c38"/></linearGradient><filter id="glow"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1200" height="760" rx="34" fill="url(#bg)"/><path d="M0 625H1200" stroke="#314b56" stroke-width="3"/><path d="M90 625H1110" stroke="#496974" stroke-width="2" stroke-dasharray="18 18"/>
<g opacity=".16" stroke="{accent}" fill="none"><circle cx="560" cy="400" r="220"/><circle cx="560" cy="400" r="150"/><path d="M160 160H1040M160 260H1040M160 360H1040"/></g>
<g stroke="{accent}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#glow)">
<circle cx="563" cy="177" r="32" fill="{accent}" stroke="none"/>
<path d="M563 213L555 330L502 430L470 600M555 330L630 430L706 590M505 270L430 360L361 470M603 266L692 225L822 280"/>
<path d="M464 608L414 650M706 598L760 648"/>
<path d="M822 280L910 246" stroke-width="10"/>
</g>
<g fill="{accent}" font-family="DM Sans,Arial,sans-serif"><text x="86" y="100" font-size="34" font-weight="700" letter-spacing="4">TENNIS UNIFIED / MEDIA STUDY</text><text x="86" y="168" font-size="58" font-weight="700">{escape(title)}</text><text x="88" y="220" font-size="28" opacity=".9" letter-spacing="2">{escape(subtitle)}</text><text x="84" y="704" font-size="22" opacity=".75">Original editorial visual · conceptual biomechanics · not a player likeness</text></g>
<g fill="#edf5f2" font-family="DM Sans,Arial,sans-serif" font-size="24"><text x="878" y="492">LOAD</text><text x="878" y="532">SEQUENCE</text><text x="878" y="572">RECOVER</text></g>
<path d="M840 466C930 420 1015 380 1080 300" stroke="{accent}" stroke-width="7" fill="none" marker-end="url(#arrow)"/><defs><marker id="arrow" markerWidth="12" markerHeight="12" refX="8" refY="4" orient="auto"><path d="M0,0 L0,8 L10,4 z" fill="{accent}"/></marker></defs>
</svg>'''
    (out/name).write_text(svg)
print(f'created {len(items)} SVG media studies')
