"""Render a sampled pin map and a count of actual upper wires from the checked receipts."""
from pathlib import Path
import csv
import json

here=Path(__file__).resolve().parent
study=json.loads((here.parents[1]/'records/channel-pins.json').read_text())
with (here/'mapping.csv').open() as stream:
    north=[r for r in csv.DictReader(stream) if r['macro']=='ucie_adapter_wrap' and r['local_y_nm']=='86358']
assert len(north)==study['plans'][1]['moved']
north.sort(key=lambda r:int(r['new_local_x_nm']))
pieces=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="570" viewBox="0 0 1100 570" role="img">',
        '<title>Adapter pin alignment and channel routing progress</title>',
        '<desc>Sampled adapter nets before and after pin changes. Vertical lines indicate aligned terminals. Stacked bars count actual wires in three partial DEF files.</desc>',
        '<rect width="1100" height="570" rx="16" fill="#f8fafc"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#172b43">']
def text(x,y,content,size=16,weight=400,color='#172b43',anchor='start'):
    pieces.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{content}</text>')
def rect(x,y,w,h,c):
    pieces.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{c}"/>')
text(40,43,'HBF channel  /  Adapter pin alignment',26,700)
text(40,72,'Each line links corresponding terminals on the channel and adapter. The outer channel pins stay fixed.',17)
for left,field,title in [(40,'old_local_x_nm','Original plan'),(570,'new_local_x_nm','Revised plan')]:
    text(left,112,title,18,700)
    text(left+488,112,'Channel edge',14,400,'#475569','end')
    rect(left,128,488,5,'#334155')
    rect(left,242,488,5,'#334155')
    for r in north[::32]:
        top=left+int(r['new_local_x_nm'])*488/435456
        bottom=left+int(r[field])*488/435456
        c='#176ba4' if r['pin'].startswith('r_lp') else '#ce5927'
        pieces.append(f'<path d="M{top:.2f} 133 L{bottom:.2f} 242" stroke="{c}" stroke-width="1.6" opacity=".82"/>')
    text(left+488,267,'Adapter edge',14,400,'#475569','end')
    group=study['plans'][0 if left==40 else -1]['groups']['PIN to u_adapter']
    text(left,268,f"{group['matched_after']:,} / {group['pairs']:,} aligned",17,700)
text(40,297,'One in 32 moved pins shown. Lines show endpoint positions, not routed tracks.',14,400,'#475569')
rect(40,317,1020,1,'#cbd5e1')
text(40,352,'Upper signal nets per channel',21,700)
cols=['#125d75','#52b8a8','#dbe4ed']
for x,c,label in zip([473,640,875],cols,['Physical endpoints','Touches a planned pin','No wire']):
    rect(x,339,13,13,c)
    text(x+20,351,label,15)
for p,y,label in zip(study['plans'],[387,438,489],['Original','North only','Three interfaces']):
    text(40,y+6,label,16,700)
    x=200
    s=p['summary']
    for num,c in zip([s['drawn']-s['with_plan'],s['with_plan'],p['undrawn']],cols):
        w=644*num/p['signal_nets']
        rect(x,y-13,w,26,c)
        x+=w
    text(1058,y+6,f"{s['drawn']:,} / {p['signal_nets']:,} wired",17,700,anchor='end')
text(40,543,'All three plans have 1,879 wires between physical endpoints. The adapter and read core still need physical layouts.',16)
pieces.append('</g></svg>')
(here.parents[2]/'wiki/channel-pins.svg').write_text('\n'.join(pieces)+'\n')
