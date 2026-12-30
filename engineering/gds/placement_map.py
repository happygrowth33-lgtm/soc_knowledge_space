"""Plot the measured reference positions in the partial stream at two scales."""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[2]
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
     '<desc>160 detailed macro placements and 64 ECC slots kept as upper metal only.</desc>',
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


def channel(x,y,scale,reverse):
    rect(x,y,width*scale,height*scale,'#e2eaee','#94aebb',0.7)
    for m in die['macros']:
        name = m['cell']
        x0,y0,w,h = bounds(m['outline_um'])
        assert x0 == y0 == 0 and len(p[name]) == m['per_channel']
        for ref in p[name]:
            assert not ref['reflect'] and not ref['rotation']
            u,v = unit*ref['x'],unit*ref['y']
            assert 0 <= u <= width-w and 0 <= v <= height-h
            a = width-u-w if reverse else u
            rect(x+a*scale,y+(height-v-h)*scale,w*scale,h*scale,
                 colors[name] if m['replaced'] else '#ffe1b6',colors[name],0.7)


text(38,42,'HBF base die',28,weight=700)
text(38,70,'16 channels  /  10.975 × 16.000 mm',16)
text(456,42,'One channel',23,weight=700)
text(456,70,'643.68 × 2,488.32 µm',16)
text(700,42,'Macro placement review',24,weight=700)
text(700,70,'Upper metal and outline compared on 10 layers',16)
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
text(208,365,'Only reviewed macros shown',16,'#5e7580',400,'middle')
text(700,139,'160',44,'#106b66',700)
text(700,164,'Detailed placements',16)
text(938,139,'64',44,'#a25a13',700)
text(938,164,'Upper metal retained',16)
text(700,220,'MACRO',13,weight=700)
text(1008,220,'PER CHANNEL',13,weight=700,anchor='end')
text(1132,220,'ON DIE',13,weight=700,anchor='end')
for i,name in enumerate(labels):
    m = next(m for m in die['macros'] if m['cell']==name)
    y = 257 + i*49
    rect(700,y-23,435,1,'#d5e2e6')
    rect(700,y-8,14,14,colors[name] if m['replaced'] else '#ffe1b6',colors[name])
    text(726,y+5,labels[name],17)
    text(1008,y+5,str(m['per_channel']),17,anchor='end')
    text(1132,y+5,str(m['placements']),17,weight=700,anchor='end')
rect(700,490,435,105,'#f9eedf')
text(715,518,'ECC stays open',18,'#804917',700)
text(715,547,'M4, V4 and M5 differ from the source drawing.',16)
text(715,572,'The 64 original placements remain in place.',16)
text(38,631,'Partial hierarchy   /   GDS reference coordinates   /   SHA-256  '+die['sha256'][:20],15,'#486470')
s.append('</g></svg>')
(root/'wiki/hbf-placement.svg').write_text('\n'.join(s)+'\n')
