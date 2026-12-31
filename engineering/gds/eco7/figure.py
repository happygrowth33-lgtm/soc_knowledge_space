"""Write a scaled diagram from the exact interface coordinates and the integration receipt."""
from pathlib import Path as P
import json
s=P('s8')
wiki=P('../../soc_knowledge_space/wiki')
parts=json.loads(P('s6/out/facing/scripts/channel/interfaces.json').read_text())
a=json.loads((s/'delivery/assembly.json').read_text())
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="588" viewBox="0 0 1200 588" role="img" aria-labelledby="title desc">','<title id="title">ECO7 physical stages for one HBF channel</title>','<desc id="desc">Scaled parent outlines with die Y increasing rightward. The read core and data manager have clock trees. The adapter is routed. Four directory instances in this channel share one master.</desc>','<rect width="1200" height="588" fill="#fbfcfe"/>','<g font-family="Arial, sans-serif">']
def text(x,y,t,z=17,ink='#19354d',bold=False,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{ink}">{t}</text>')
def box(x,y,w,h,fill,edge='#fff'):
    out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{edge}"/>')
text(42,43,'HBF channel',29,bold=True)
text(1156,40,'ECO7   /   PARTIAL GDS',16,'#8a4719',True,'end')
text(42,73,'One of 16 channels. The long axis follows die Y. Each outline uses the planned dimensions and location.',17)
scl=1116/2488.32
def xy(x,y):return 42+y*scl,115+x*scl
box(42,115,1116,644*scl,'#f0f3f6','#bacbd6')
for v in parts:
    n=v['name']
    x,y=xy(v['x'],v['y'])
    w,h=scl*v['h'],scl*v['w']
    color={'hbf_rd_core':'#ffe2a8','hbf_dat':'#ffe2a8','ucie_adapter_wrap':'#007970'}.get(n,'#c9d9e9')
    box(x,y,w,h,color)
    title={'hbf_rd_core':'Read core','hbf_dat':'Data','ucie_adapter_wrap':'Adapter','hbf_blk':'Block control','hbf_boot':'Boot','hbf_wr_ctl':'Write','hbf_link_dev':'Link','hbf_route':'Route','hbf_mgt':'Mgt'}[n]
    X,Y=x+w/2,y+h/2
    if n=='hbf_rd_core':
        text(X,Y-5,title,23,bold=True,anchor='middle')
        text(X,Y+23,'64,303 cells after CTS',17,anchor='middle')
        for b,dx,dy in a['parents'][2]['read_children']:
            if b!='hbf_rd_dir':continue
            px,py=xy(v['x']+dx/4000,v['y']+dy/4000)
            box(px,py,86.4*scl,86.4*scl,'#453884')
            text(px+19,py+25,'D',17,'white',True,'middle')
    elif w<65:
        out.append(f'<g transform="translate({X:.1f} {Y:.1f}) rotate(-90)">')
        text(0,5,title,14 if n!='ucie_adapter_wrap' else 17,'#fff' if n=='ucie_adapter_wrap' else '#19354d',True,'middle')
        out.append('</g>')
    else:text(X,Y+6,title,18 if w>100 else 15,bold=True,anchor='middle')
for pos in [0,500,1000,1500,2000,2488.32]:
    x,y=xy(0,pos)
    text(x,105,f'{pos:,} µm',13,'#526f82',False,'start' if pos==0 else 'end' if pos>2400 else 'middle')
for x,col,t in [(42,'#ffe2a8','Clock tree only'),(286,'#007970','Detailed route'),(502,'#453884','Directory × 4'),(746,'#c9d9e9','Earlier layouts')]:
    box(x,429,18,18,col);text(x+28,444,t,17)
text(42,496,'Upper signal nets per channel',18,bold=True)
text(1156,496,'13,113 drawn    /    40,895 open',18,bold=True,anchor='end')
box(42,511,1116,18,'#dce3eb')
box(42,511,1116*a['straight']/a['upper_nets'],18,'#007970')
text(42,562,'Drawn wires cover 24.3% of 54,008 nets. Routing, SRAM interiors, timing closure and physical checks remain open.',17)
out+=['</g>','</svg>']
(wiki/'eco7-stages.svg').write_text('\n'.join(out)+'\n')
