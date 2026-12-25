# coding: utf-8
"""R93AF original frame-only boolean recipe, isolated for the source-available snapshot.
The nominal geometry operations below are unchanged. No PCB or private assembly inputs.
"""
from pathlib import Path
import argparse, hashlib, json, trimesh
from shapely import wkt, set_precision
from shapely.ops import unary_union
from OCP.TopTools import TopTools_ListOfShape
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
import kernel as k

base=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--out',type=Path,default=base/'result')
ap.add_argument('--reference-frame',type=Path,help='Optional reference only; omit for independent frame construction')
a=ap.parse_args()
out=a.out.resolve()
out.mkdir(exist_ok=True,parents=True)
j=json.loads((base/'manifest.json').read_text('utf8'))
load=lambda name:wkt.loads((base/name).read_text('utf8'))
H=lambda name:hashlib.sha256(name.read_bytes()).hexdigest()
def write_part(s,n):
    return k.step(s,out/(n+'.step'))

if a.reference_frame:
 frame=k.readstep(a.reference_frame);assert H(a.reference_frame)==j['frame_reference_STEP_sha']
else:
 # Same complete WKT boolean operations performed as exact planar layer sections before extrusion.
 # No new geometry; avoids OCC sliver faces when a .0475mm extension is serial-fused onto an existing near-coincident face.
 assert not j['frame_cuts']
 flat=j['base_frame_layers']+[q for branch in j['extra_branches']for q in branch]
 events=[q for q in flat]+[j['late_4_core_install_relief'],j['R92_stop_extension'],j['R92_free_tip_print_reform_cut']]+j['R92_whole_frame_local_adds']+j.get('R92_tip_extensions',[])+j.get('R92_extra_cap_cuts',[])
 ZZ=set(z for q in events for z in q['z']);ZZ.update([-1.37,1.93,*j['key_actz'],*j['R92_dam_z'],1.05,1.92]);ZZ=sorted(ZZ)
 L=[]
 for lo,hi in zip(ZZ,ZZ[1:]):
  mid=(lo+hi)/2
  # Original source first fuses base/branch, then wet and key access, followed by dam/keys, relief, same stop, same tips.
  G=unary_union([load(q['wkt'])for q in flat if q['z'][0]<=mid<q['z'][1]])
  if -1.37<=mid<1.93:G=G.difference(load(j['wet']).union(load(j['key_wet'])))
  if j['key_actz'][0]<=mid<j['key_actz'][1]:G=G.difference(load(j['key_act']))
  if j['R92_dam_z'][0]<=mid<j['R92_dam_z'][1]:G=G.union(load(j['dam']))
  if 1.05<=mid<1.92:G=G.union(load(j['keys']))
  q=j['late_4_core_install_relief']
  if q['z'][0]<=mid<q['z'][1]:G=G.difference(load(q['wkt']))
  q=j['R92_stop_extension']
  if q['z'][0]<=mid<q['z'][1]:G=G.union(load(q['wkt']))
  for q in j.get('R92_tip_extensions',[]):
   if q['z'][0]<=mid<q['z'][1]:G=G.union(load(q['wkt']))
  q=j['R92_free_tip_print_reform_cut']
  if q['z'][0]<=mid<q['z'][1]:G=G.difference(load(q['wkt']))
  for q in j['R92_whole_frame_local_adds']:
   if q['z'][0]<=mid<q['z'][1]:G=G.union(load(q['wkt']))
  for q in j.get('R92_extra_cap_cuts',[]):
   if q['z'][0]<=mid<q['z'][1]:G=G.difference(load(q['wkt']))
  G=set_precision(G,1e-5)
  if G.area>1e-6:
   if L and abs(L[-1][2]-lo)<1e-8 and G.symmetric_difference(L[-1][0]).area<1e-8:L[-1]=(L[-1][0],L[-1][1],hi)
   else:L.append((G,lo,hi))
 ss=[k.prism(p,lo,hi,.002)for G,lo,hi in L for p in k.polygons(G)if p.area>1e-5]
 A=TopTools_ListOfShape();B=TopTools_ListOfShape();A.Append(ss[0])
 for x in ss[1:]:B.Append(x)
 f=BRepAlgoAPI_Fuse();f.SetArguments(A);f.SetTools(B);f.SetFuzzyValue(.00002);f.SetToFillHistory(False);f.Build();assert f.IsDone();frame=f.Shape()
 un=k.ShapeUpgrade_UnifySameDomain(frame,True,True,False);un.Build();frame=un.Shape()
 print('R92K true layer composited frame',len(L),len(ss),k.nsol(frame),k.BRepCheck_Analyzer(frame).IsValid(),flush=True)
 assert k.nsol(frame)==1 and k.BRepCheck_Analyzer(frame).IsValid()
 (out/'R93_HQ0p8_same_frame_planar_composed_layer_receipt.json').write_text(json.dumps({'layers':[{'z':[lo,hi],'area':G.area}for G,lo,hi in L],'integrated_nominal_WKT_volume':sum(G.area*(hi-lo)for G,lo,hi in L),'actual_fused_shape_volume':k.volume(frame),'source_exact_nominal_no_new_XY':True,'geometric_tessellation_tolerance_mm':.002},indent=2),'utf8')
frame=write_part(frame,'Frame_R93_one_piece_1p0_HRO13B_ALPS_HQ0p8_reformed_conditional');mm=k.mesh(frame);mm.merge_vertices(digits_vertex=5);mm.update_faces(mm.nondegenerate_faces());mm.update_faces(mm.unique_faces());mm.remove_unreferenced_vertices();mm.export(out/'Frame_R93_one_piece_1p0_HRO13B_ALPS_HQ0p8_reformed_conditional.stl');assert trimesh.load(out/'Frame_R93_one_piece_1p0_HRO13B_ALPS_HQ0p8_reformed_conditional.stl',force='mesh',process=True).is_watertight;print('cold frame',k.fp(frame),flush=True)
