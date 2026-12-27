import os
from collections import defaultdict
from pathlib import Path
import bpy, bmesh
from mathutils import Vector

root=Path(os.environ["CHEYANNE_REVIEW"])
source=root/"dct-source/stream"
out=root/"outfit-right-shorts"
out.mkdir(exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()
assert bpy.ops.sollumz.import_assets(directory=str(source/"cheyanne"),
    files=[{"name":name} for name in ("uppr_000_u.ydd","berd_000_u.ydd")],
    use_custom_settings=True,dwd_import_external_skeleton="SAVED",
    dwd_import_external_skeleton_saved_path=str(source/"cheyanne.yft"))=={"FINISHED"}
shirt,shorts=[next(o for o in bpy.data.objects[name].children_recursive if o.type=="MESH")
              for name in ("uppr_000_u","berd_000_u")]
mesh=bmesh.new()
mesh.from_mesh(shirt.data)
by_coord=defaultdict(list)
for face in mesh.faces:
    for v in face.verts:
        by_coord[tuple(round(x,5) for x in v.co)].append(face)
visited=set()
patches=[]
for face in mesh.faces:
    if face in visited:
        continue
    visited.add(face)
    group=[face]
    for item in group:
        for v in item.verts:
            for neighbor in by_coord[tuple(round(x,5) for x in v.co)]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    group.append(neighbor)
    center=sum((f.calc_center_median() for f in group),Vector())/len(group)
    if len(group)==11 and .25<abs(center.x)<.32 and .38<center.z<.44:
        patches.append(group)
assert len(patches)==2
bmesh.ops.delete(mesh,geom=[f for patch in patches for f in patch],context="FACES")
bmesh.ops.delete(mesh,geom=[v for v in mesh.verts if not v.link_faces],context="VERTS")
mesh.to_mesh(shirt.data)
mesh.free()

def ease(v):
    v=max(0,min(1,v))
    return v*v*(3-2*v)

count=0
largest=0
for v in shorts.data.vertices:
    x,y,z=v.co
    band=ease((z+.18)/.045)*ease((.057-z)/.045)
    side=ease((-x-.072)/.030)
    toward=Vector((-.078-x,.004-y,0))
    depth=.008*band*side*ease((.035-y)/.045)
    if depth:
        v.co+=toward.normalized()*depth
        count+=1
        largest=max(largest,depth)
shorts.data.update()
print("Removed sleeve faces: 22; shorts adjusted vertices:", count, "max inset mm:", round(largest*1000,1))
bpy.ops.object.select_all(action="DESELECT")
for name in ("uppr_000_u","berd_000_u"):
    bpy.data.objects[name].select_set(True)
assert bpy.ops.sollumz.export_assets(directory=str(out),use_custom_settings=True,direct_export=True,limit_to_selected=True,
    target_formats={"NATIVE"},target_versions={"GEN9"},exclude_skeleton=True)=={"FINISHED"}
