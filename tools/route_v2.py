"""Conservative task routing. A plan is not an execution or acceptance result."""
import argparse
import json

ROUTES = {
    'culture': [('webgpu', 'candidate'), ('egl_glsl', 'benchmark'), ('offline_render', 'candidate')],
    'building_3d': [('cycles', 'archived_evidence')],
    'building_raster': [('pixel_gate', 'synthetic_test')],
    'reconstruction': [('photogrammetry', 'candidate'), ('photo_mesh', 'archived_evidence')],
    'parametric': [('geometry_nodes', 'archived_evidence'), ('houdini', 'candidate')],
}

def plan(task, available, *, inputs_authorized=False, parent_locked=False, allow_fallback=False):
    if task not in ROUTES or not isinstance(available, dict) or any(type(x) is not bool for x in available.values()):
        raise ValueError('invalid task or availability map')
    if not inputs_authorized or not parent_locked:
        return {'state': 'blocked', 'reason': 'input permission or baseline lock missing'}
    for i, (route, level) in enumerate(ROUTES[task]):
        if i and not allow_fallback:
            break
        if available.get(route) is True:
            return {'state': 'prototype_only', 'route': route, 'evidence_level': level,
                    'fallback': i > 0, 'production_approved': False}
    return {'state': 'blocked', 'reason': 'no confirmed eligible backend; do not silently substitute task type'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('request', help='JSON file containing plan arguments')
    a=p.parse_args()
    with open(a.request, encoding='utf-8') as f:
        r=plan(**json.load(f))
    print(json.dumps(r, ensure_ascii=False, indent=2))
    return 2 if r['state']=='blocked' else 0

if __name__=='__main__':
    raise SystemExit(main())
