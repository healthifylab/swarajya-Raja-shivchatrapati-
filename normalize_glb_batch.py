"""
SWARAJYA 3D — GLB batch normalizer for Blender 4.x
Usage:
  blender -b --python tools/normalize_glb_batch.py -- --input ./incoming --output ./normalized --manifest ./models/asset_manifest.json
This normalizes scale and ground contact only. It does NOT rig, retopologize,
bake textures, or guarantee animation compatibility. Review each export in-engine.
"""
import bpy, os, sys, json, math
from mathutils import Vector

def args_after_dashes():
    a = sys.argv
    return a[a.index("--")+1:] if "--" in a else []

def parse_args():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--manifest", required=True)
    return p.parse_args(args_after_dashes())

def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

def import_glb(path):
    bpy.ops.import_scene.gltf(filepath=path)
    return list(bpy.context.scene.objects)

def world_bounds(objects):
    points=[]
    for obj in objects:
        if obj.type == "MESH":
            points.extend([obj.matrix_world @ Vector(corner) for corner in obj.bound_box])
    if not points:
        return None
    mn=Vector((min(v.x for v in points),min(v.y for v in points),min(v.z for v in points)))
    mx=Vector((max(v.x for v in points),max(v.y for v in points),max(v.z for v in points)))
    return mn,mx

def normalize(objects, target_h):
    bounds=world_bounds(objects)
    if not bounds: raise RuntimeError("No mesh geometry found")
    mn,mx=bounds
    h=mx.z-mn.z
    if h <= 1e-5: raise RuntimeError("Invalid/zero model height")
    scale=target_h/h
    root=bpy.data.objects.new("SWARAJYA_ROOT",None)
    bpy.context.collection.objects.link(root)
    for obj in objects:
        if obj.parent is None:
            obj.parent=root
    root.scale=(scale,scale,scale)
    bpy.context.view_layer.update()
    bounds=world_bounds(objects)
    mn,mx=bounds
    root.location.z -= mn.z
    bpy.context.view_layer.update()
    # Apply root scale while preserving hierarchy.
    bpy.context.view_layer.objects.active=root
    root.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    root.select_set(False)

def export_glb(path):
    bpy.ops.export_scene.gltf(
        filepath=path, export_format="GLB",
        export_apply=True, export_yup=True,
        export_animations=True, export_skins=True,
        export_materials="EXPORT"
    )

def main():
    a=parse_args()
    with open(a.manifest,encoding="utf-8") as f: manifest=json.load(f)
    os.makedirs(a.output,exist_ok=True)
    ok=[]; failed=[]
    for item in manifest["assets"]:
        rel=item["path"].replace("models/","",1)
        src=os.path.join(a.input,rel)
        dst=os.path.join(a.output,rel)
        if not os.path.isfile(src):
            failed.append((item["id"],"missing source: "+src)); continue
        try:
            clear_scene()
            objs=import_glb(src)
            normalize(objs,float(item["target_height_m"]))
            os.makedirs(os.path.dirname(dst),exist_ok=True)
            export_glb(dst)
            ok.append(item["id"])
            print("[OK]",item["id"],"->",dst)
        except Exception as e:
            failed.append((item["id"],str(e)))
            print("[FAIL]",item["id"],e)
    print("\\nRESULT:",len(ok),"exported,",len(failed),"failed")
    for x in failed: print("FAILED:",x)

if __name__=="__main__": main()
