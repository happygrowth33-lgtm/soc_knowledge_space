"""Plot the measured reference positions in the assembled stream at two scales."""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[3]
records = root/'engineering/records'
die = json.loads((records/'die-detail.json').read_text())
refs = json.loads((records/'die-placements.json').read_text())
assert die['sha256'] == refs['sha256'] and die['source'] == refs['source']
p = refs['placements']
unit = refs['dbu_um']
# flow/plan/channel.json, SHA-256 e815f586ccc8f2097389cc606b20dec1c946da593d4b0786e3395a2434d5ce2e
width, height = 643.68, 2488.32
colors = dict(hbf_rd_dir='#2767bb', hbf_rd_port='#44ac9b', hbf_blk='#6254a4',
              hbf_wr_ctl='#1b6274', hbf_ecc_dec='#cf7b24')
labels = dict(hbf_rd_dir='Read directory', hbf_rd_port='Read port', hbf_blk='Block manager',
              hbf_wr_ctl='Write controller', hbf_ecc_dec='ECC decoder')
s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 652" role="img">',
     '<title>HBF base die with the 16 channel placements and a close-up of one channel</title>',
     '<desc>288 channel placements and 128 pin-chain sites. Memory cells use LEF abstracts.</desc>',
     '<rect width="1180" height="652" fill="#f6f9fa"/>',
     '<g font-family="Arial, Helvetica, sans-serif">']


def rect(x,y,w,h,fill,edge='none',stroke=1):
    s.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" '
             f'fill="{fill}" stroke="{edge}" stroke-width="{stroke}"/>')


def text(x,y,t,size=16,fill='#18384b',weight=400,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
             f'fill="{fill}" text-anchor="{anchor}">{escape(t)}</text>')


def bounds(outline):
    return list(map(float,re.findall(r'-?[\d.]+',outline)))


ev = root/'wiki/evidence/p0'
current = json.loads((ev/'resolved.json').read_text())
readback = json.loads((ev/'independent.json').read_text())
chain = json.loads((ev/'pin-chain.json').read_text())
assert current['source']==die['sha256'] and current['sha256']==readback['sha256']
assert len(chain)==current['pin_chain_placements']
colors.update(hbf_link_dev='#8c4c85', hbf_mgt='#779b31', hbf_boot='#b64f51', hbf_route='#203e51')
labels.update(hbf_link_dev='Link device', hbf_mgt='Management', hbf_boot='Boot', hbf_route='Router')
sizes = {m['cell']:bounds(m['outline_um'])[2:] for m in die['macros']}
sizes.update({m['cell']:[v*current['dbu'] for v in bounds(m['outline'])[2:]] for m in current['macros']})
sites = {k.removesuffix('_detail'):v for k,v in readback['locations'].items()}
assert sum(map(len,sites.values()))*16 == current['detailed_channel_placements']

def channel(x,y,scale,reverse):
    rect(x,y,width*scale,height*scale,'#e2eaee','#94aebb',0.7)
    for name,coords in sites.items():
        w,h = sizes[name]
        for u,v in coords:
            assert 0 <= u <= width-w and 0 <= v <= height-h
            a = width-u-w if reverse else u
            rect(x+a*scale,y+(height-v-h)*scale,w*scale,h*scale,colors[name],'white',0.3)


text(38,42,'HBF base die',28,weight=700)
text(38,70,'16 channels  /  10.975 × 16.000 mm',16)
text(456,42,'One channel',23,weight=700)
text(456,70,'643.68 × 2,488.32 µm',16)
text(700,42,'Macro placement review',24,weight=700)
text(700,70,'16 channels, plus a separate pin chain',16)
xmin,ymin,xmax,ymax = bounds(die['bounds_um'])
k = 496/(ymax-ymin)
rect(38,99,(xmax-xmin)*k,496,'white','#597789',1.4)
for ref in p['hbf_base_die_ch']:
    mirror = ref['reflect']
    assert ref['rotation'] == (180 if mirror else 0)
    left = ref['x']*unit - (width if mirror else 0)
    top = ref['y']*unit + height
    channel(38+(left-xmin)*k,99+(ymax-top)*k,k,mirror)
channel(473,99,496/height,False)
for x,y,w,h in chain:
    rect(38+(x-xmin)*k,99+(ymax-y-h)*k,w*k,h*k,'#89b6ce','white',0.3)
text(700,137,'288',42,'#106b66',700)
text(700,161,'Channel placements',16)
text(938,137,'128',42,'#396e8a',700)
text(938,161,'Pin-chain sites',16)
text(700,202,'MACRO',13,weight=700)
text(1008,202,'PER CHANNEL',13,weight=700,anchor='end')
text(1132,202,'ON DIE',13,weight=700,anchor='end')
for i,name in enumerate(labels):
    y = 227 + i*33
    rect(700,y-16,435,1,'#d5e2e6')
    rect(700,y-7,14,14,colors[name])
    text(726,y+5,labels[name],16)
    text(1008,y+5,str(len(sites[name])),16,anchor='end')
    text(1132,y+5,str(len(sites[name])*16),16,weight=700,anchor='end')
rect(700,520,435,75,'#f9eedf')
text(715,546,'Engineering assembly',17,'#804917',700)
text(715,573,'21 memory abstracts. Top routing remains open.',16)
text(38,631,'Placement view   /   No signal routes shown   /   GDS SHA-256  '+current['sha256'][:20],15,'#486470')
s.append('</g></svg>')
(root/'wiki/hbf-assembly.svg').write_text('\n'.join(s)+'\n')
