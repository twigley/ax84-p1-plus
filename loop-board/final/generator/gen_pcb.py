import os, sys, uuid, importlib, re
sys.path.insert(0,'/tmp/lp')
from sx import parse, dump
import netlist, place
importlib.reload(netlist); importlib.reload(place)
from netlist import PARTS

PADMIN={'Q1':1.8,'RV6':1.8,'RV7':1.8}
DRILL={'C21':1.1,'C22A':0.9,'C22B':0.9,'C23A':0.9,'C23B':0.9,'C24':1.0,'C25':0.9,'D3':0.9}
def S(x): return ('s',x)
def uid(): return str(uuid.uuid4())
def lib(fp):
    l,n=fp.split(':')
    return parse(open('/usr/share/kicad/footprints/%s.pretty/%s.kicad_mod'%(l,n)).read())

nets={'':0}
for p in PARTS.values():
    for n in p[3].values():
        nets.setdefault(n,len(nets))

def fmt(v): 
    s=('%.4f'%v).rstrip('0').rstrip('.')
    return s if s!='-0' else '0'

def fp_instance(ref,val,fpname,x,y,rot,pins,flat=False):
    t=lib(fpname)
    if ref=='Q1':
        for e in t:
            if isinstance(e,list) and e[0]=='pad' and e[1][1]=='3':
                for z in e:
                    if isinstance(z,list) and z[0]=='at': z[1]='7.62'
    out=['footprint',S(fpname),['layer',S('F.Cu')],['tstamp',uid()],['at',fmt(x),fmt(y)]+([fmt(rot)] if rot else [])]
    for e in t[2:]:
        if not isinstance(e,list): continue
        k=e[0]
        if k in ('version','generator','tedit','layer','tstamp'): continue
        if flat and k in ('fp_circle','fp_line','fp_arc','fp_poly','fp_rect') and any(isinstance(z,list) and z[0]=='layer' and z[1][1] in ('F.SilkS','F.CrtYd','F.Fab') for z in e):
            continue
        if k=='fp_text':
            if e[1]=='reference': e=['fp_text','reference',S(ref)]+e[3:]
            elif e[1]=='value': e=['fp_text','value',S(val)]+e[3:]
        if k=='pad':
            num=e[1][1]
            pol=PADMIN.get(ref,2.0)
            for z in e:
                if isinstance(z,list) and z[0]=='size':
                    a,b=float(z[1]),float(z[2])
                    if a<pol or b<pol:
                        if e[3]=='oval' or e[3]=='circle': e[3]='circle'; z[1]=fmt(max(a,pol)); z[2]=fmt(max(b,pol))
                        else: z[1]=fmt(max(a,pol)); z[2]=fmt(max(b,pol))
                if isinstance(z,list) and z[0]=='drill' and ref in DRILL: z[1]=str(DRILL[ref])
            if num in pins:
                e=e+[['net',str(nets[pins[num]]),S(pins[num])]]
        out.append(e)
    if flat:
        for lay,w,mg in (('F.SilkS',0.2,0),('F.CrtYd',0.05,0.25)):
            out.append(['fp_rect',['start',fmt(-4-mg),fmt(2-mg)],['end',fmt(9+mg),fmt(27+mg)],['stroke',['width',fmt(w)],['type','default']],['fill','none'],['layer',S(lay)],['tstamp',uid()]])
    return out

b=['kicad_pcb',['version','20221018'],['generator',S('pcbnew')],
 ['general',['thickness','1.6']],['paper',S('A4')],
 ['layers',['0',S('F.Cu'),'signal'],['31',S('B.Cu'),'signal'],['32',S('B.Adhes'),'user',S('B.Adhesive')],['33',S('F.Adhes'),'user',S('F.Adhesive')],
  ['34',S('B.Paste'),'user'],['35',S('F.Paste'),'user'],['36',S('B.SilkS'),'user',S('B.Silkscreen')],['37',S('F.SilkS'),'user',S('F.Silkscreen')],
  ['38',S('B.Mask'),'user'],['39',S('F.Mask'),'user'],['40',S('Dwgs.User'),'user',S('User.Drawings')],['41',S('Cmts.User'),'user',S('User.Comments')],
  ['44',S('Edge.Cuts'),'user'],['45',S('Margin'),'user'],['46',S('B.CrtYd'),'user',S('B.Courtyard')],['47',S('F.CrtYd'),'user',S('F.Courtyard')],['48',S('B.Fab'),'user'],['49',S('F.Fab'),'user']],
 ['setup',['pad_to_mask_clearance','0'],['pcbplotparams',['layerselection','0x00010fc_ffffffff'],['plot_on_all_layers_selection','0x0000000_00000000'],['usegerberextensions','false'],['mirror','false'],['svguseinch','false'],['svgprecision','4']]]]
for n,i in nets.items(): b.append(['net',str(i),S(n)])
for ref,(sym,val,fpn,pins) in PARTS.items():
    x,y,rot=place.POS[ref]
    b.append(fp_instance(ref,val,fpn,x,y,rot,pins,flat=(ref=='C24' and not os.environ.get('UPRIGHT'))))
for i,(x,y) in enumerate(place.HOLES):
    h=fp_instance('H%d'%(i+1),'M3','MountingHole:MountingHole_3.2mm_M3',x,y,0,{})
    b.append(h)
W,H=place.BOARD
import os
VAR=os.environ.get('VARIANT','')
if VAR=='1layer':
    lay=[x for x in b if isinstance(x,list) and x[0]=='layers'][0]
    lay[:]=[l for l in lay if not (isinstance(l,list) and l[0]=='31')]
if VAR=='fkeepout':
    b.append(['zone',['net','0'],['net_name',S('')],['layer',S('F.Cu')],['tstamp',uid()],['hatch','edge','0.5'],['connect_pads',['clearance','0']],['min_thickness','0.25'],['keepout',['tracks','not_allowed'],['vias','not_allowed'],['pads','allowed'],['copperpour','allowed'],['footprints','allowed']],['fill',['thermal_gap','0.5'],['thermal_bridge_width','0.5']],['polygon',['pts',['xy','0','0'],['xy',fmt(W),'0'],['xy',fmt(W),fmt(H)],['xy','0',fmt(H)]]]])
pts=[(0,0),(W,0),(W,H),(0,H),(0,0)]
for a,c in zip(pts,pts[1:]):
    b.append(['gr_line',['start',fmt(a[0]),fmt(a[1])],['end',fmt(c[0]),fmt(c[1])],['stroke',['width','0.1'],['type','default']],['layer',S('Edge.Cuts')],['tstamp',uid()]])
import json
if os.path.exists('/tmp/lp/tracks.json') and not os.environ.get('NOTRACKS'):
    for name,w,a,c in json.load(open('/tmp/lp/tracks.json')):
        b.append(['segment',['start',fmt(a[0]),fmt(a[1])],['end',fmt(c[0]),fmt(c[1])],['width',fmt(w)],['layer',S('B.Cu')],['net',str(nets[name])],['tstamp',uid()]])
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/lp/loop/loop.kicad_pcb'
open(out,'w').write(dump(b)+'\n')
print('wrote',out)
