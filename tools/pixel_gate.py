"""Strict 8-bit lossless raster edit boundary gate; not a visual or 3D review."""
import argparse
import json
import numpy as np
from PIL import Image


def compare(before, after, allowed, protected):
    if before.shape != after.shape or before.ndim != 3 or before.shape[2] not in (3, 4):
        raise ValueError('matching RGB/RGBA arrays required')
    if before.dtype != np.uint8 or after.dtype != np.uint8:
        raise ValueError('8-bit images required')
    if allowed.shape != before.shape[:2] or protected.shape != allowed.shape:
        raise ValueError('mask dimensions must match image')
    if allowed.dtype != bool or protected.dtype != bool:
        raise ValueError('boolean masks required')
    editable = allowed & ~protected
    if not editable.any() or editable.all():
        raise ValueError('nonempty editable and locked regions required')
    changed = np.any(before != after, axis=2)
    outside = int((changed & ~allowed).sum())
    locked = int((changed & protected).sum())
    return {'pass': outside == locked == 0, 'outside_changed': outside,
            'protected_changed': locked, 'editable_changed': int((changed & editable).sum()),
            'editable_pixels': int(editable.sum()), 'changed_pixels': int(changed.sum())}


def read_image(path):
    with Image.open(path) as im:
        if im.format != 'PNG' or im.mode not in ('RGB', 'RGBA'):
            raise ValueError('use lossless 8-bit RGB/RGBA PNG')
        return np.array(im)


def read_mask(path):
    with Image.open(path) as im:
        if im.format != 'PNG' or im.mode != 'L':
            raise ValueError('use grayscale L PNG masks')
        a = np.array(im)
        if not np.isin(a, [0, 255]).all():
            raise ValueError('mask must contain only 0 and 255')
        return a == 255


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('before', 'after', 'allowed', 'protected'):
        p.add_argument(name)
    a = p.parse_args()
    try:
        r = compare(read_image(a.before), read_image(a.after), read_mask(a.allowed), read_mask(a.protected))
    except (ValueError, OSError) as e:
        print(json.dumps({'error': str(e)}))
        return 2
    print(json.dumps(r, indent=2))
    return 0 if r['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
