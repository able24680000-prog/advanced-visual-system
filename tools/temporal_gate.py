"""Temporal instability diagnostic on explicitly static, fixed-camera ROIs only.
Not a moving-camera flicker detector. Scores are 8-bit luma units.
"""
import argparse,json
import numpy as np
from PIL import Image


def measure(frames, mask):
    a=np.asarray(frames,dtype=np.float32)
    m=np.asarray(mask,dtype=bool)
    if a.ndim!=3 or len(a)<5 or a.shape[1:]!=m.shape or m.sum()<16:
        raise ValueError('need >=5 matching luma frames and >=16 ROI pixels')
    if not np.isfinite(a).all() or a.min()<0 or a.max()>255:
        raise ValueError('luma must be finite and in [0,255]')
    # Second temporal difference, suppresses linear exposure ramps.
    d=(a[2:,m]-2*a[1:-1,m]+a[:-2,m])/2
    global_signal=np.median(d,axis=1)
    local=np.abs(d-global_signal[:,None])
    return {'frames':int(len(a)),'roi_pixels':int(m.sum()),
            'global_curvature_p95':float(np.percentile(np.abs(global_signal),95)),
            'local_curvature_p95':float(np.percentile(local,95)),
            'global_peak_frame':int(np.argmax(np.abs(global_signal))+1)}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mask',required=True);p.add_argument('frames',nargs='+');a=p.parse_args()
    with Image.open(a.mask) as im: mask=np.array(im.convert('L'))==255
    frames=[]
    for path in a.frames:
        with Image.open(path) as im:frames.append(np.array(im.convert('L')))
    print(json.dumps(measure(frames,mask),indent=2))
if __name__=='__main__':main()
