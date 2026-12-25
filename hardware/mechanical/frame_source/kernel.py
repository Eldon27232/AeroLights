# -*- coding:utf-8 -*-
"""Portable editable AeroLights D5 R76 frame and TWO simple stock-lock drawers.
Inputs local WKT/JSON only. Standard millimeters for STEP/STL. Optional whole assembly GLB in metres.
Reconstruct exact digital geometry. Physical fit/reversed-cell/stock work and supplier assembly not released.
"""
from pathlib import Path
import argparse,math,hashlib,json,csv,ast
import numpy as np,trimesh
from shapely import wkt,set_precision
from shapely.geometry import Point,box,Polygon
from shapely.geometry.polygon import orient
from shapely.affinity import affine_transform,rotate,translate
from OCP.gp import gp_Pnt,gp_Vec,gp_Dir,gp_Ax2,gp_Trsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakeSphere
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.STEPControl import STEPControl_Writer,STEPControl_Reader,STEPControl_AsIs
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopAbs import TopAbs_SOLID,TopAbs_FACE,TopAbs_REVERSED
from OCP.TopExp import TopExp_Explorer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool,BRep_Builder
from OCP.TopoDS import TopoDS,TopoDS_Compound
from OCP.TopLoc import TopLoc_Location
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
def polygons(g):
 if g.geom_type=='Polygon':yield g
 elif hasattr(g,'geoms'):
  for k in g.geoms:yield from polygons(k)
def readg(p):return wkt.loads((base/p).read_text(encoding='utf8'))
def prism(pg,z0,z1,simplify=.008):
 pg=orient(pg.simplify(simplify,preserve_topology=True),sign=1)
 def wire(l):
  b=BRepBuilderAPI_MakePolygon()
  for x,y in list(l.coords)[:-1]:b.Add(gp_Pnt(x,y,z0))
  b.Close();return b.Wire()
 f=BRepBuilderAPI_MakeFace(wire(pg.exterior))
 for q in pg.interiors:f.Add(wire(q))
 s=BRepPrimAPI_MakePrism(f.Face(),gp_Vec(0,0,z1-z0)).Shape();assert BRepCheck_Analyzer(s).IsValid();return s
def nsol(s):
 e=TopExp_Explorer(s,TopAbs_SOLID);i=0
 while e.More():i+=1;e.Next()
 return i
def volume(s):
 p=GProp_GProps();BRepGProp.VolumeProperties_s(s,p);return abs(p.Mass())
def fp(s):
 box=Bnd_Box();BRepBndLib.Add_s(s,box);return {'solid_count':nsol(s),'volume_mm3':volume(s),'bounding_box_mm':list(box.Get())}
def fuse(ss):
 s=ss[0]
 for k in ss[1:]:
  b=BRepAlgoAPI_Fuse(s,k);b.Build();assert b.IsDone();s=b.Shape()
 u=ShapeUpgrade_UnifySameDomain(s,True,True,False);u.Build();s=u.Shape();assert BRepCheck_Analyzer(s).IsValid();return s
def cut(a,b):
 q=BRepAlgoAPI_Cut(a,b);q.Build();assert q.IsDone();return q.Shape()
def readstep(path):
 q=STEPControl_Reader();assert q.ReadFile(str(path))==IFSelect_RetDone;q.TransferRoots();s=q.OneShape();assert BRepCheck_Analyzer(s).IsValid();return s
def step(s,path):
 w=STEPControl_Writer();assert w.Transfer(s,STEPControl_AsIs)==IFSelect_RetDone and w.Write(str(path))==IFSelect_RetDone;return readstep(path)
def mesh(s):
 b=BRepMesh_IncrementalMesh(s,.018,False,.18,True);b.Perform();vs=[];fs=[];e=TopExp_Explorer(s,TopAbs_FACE)
 while e.More():
  f=TopoDS.Face_s(e.Current());l=TopLoc_Location();t=BRep_Tool.Triangulation_s(f,l)
  if t is not None:
   i=len(vs)
   for k in range(1,t.NbNodes()+1):
    p=t.Node(k).Transformed(l.Transformation());vs.append([p.X(),p.Y(),p.Z()])
   for k in range(1,t.NbTriangles()+1):
    a,b,c=t.Triangle(k).Get();ff=[i+a-1,i+b-1,i+c-1];fs.append(ff[::-1]if f.Orientation()==TopAbs_REVERSED else ff)
  e.Next()
 m=trimesh.Trimesh(np.array(vs),np.array(fs),process=True);m.merge_vertices(digits_vertex=6);return m

def layers(src,merge=False,simplify=.008):
 L=[(readg(x['wkt']),float(x['z'][0]),float(x['z'][1]))for x in src];M=[]
 for g,lo,hi in L:
  if merge and M and abs(M[-1][2]-lo)<1e-8 and M[-1][0].symmetric_difference(g).area<1e-7:M[-1]=(M[-1][0],M[-1][1],hi)
  else:M.append((g,lo,hi))
 return fuse([prism(q,lo,hi,simplify)for g,lo,hi in M for q in polygons(set_precision(g,1e-5))if q.area>1e-5])

def trlocal(g,C,inn,lat):return affine_transform(g,[inn[0],lat[0],inn[1],lat[1],C[0],C[1]])
