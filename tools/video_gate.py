"""Strict CFR video delivery checks. No aesthetic or visual-content judgement."""
import argparse, json, subprocess, sys
from fractions import Fraction

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=180)

def verify(path, width, height, fps, frames, require_audio=False):
    fps=Fraction(fps)
    if fps<=0 or min(width,height,frames)<=0: raise ValueError('positive dimensions, fps and frame count required')
    p=run(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-show_frames','-show_entries','stream=width,height,codec_name,time_base,avg_frame_rate:frame=best_effort_timestamp','-of','json',path])
    if p.returncode or p.stderr.strip(): raise ValueError('ffprobe failed: '+p.stderr[:300])
    d=json.loads(p.stdout); s=d['streams'][0]; ts=[int(f['best_effort_timestamp']) for f in d['frames']]; tb=Fraction(s['time_base'])
    if not ts: raise ValueError('no video frames')
    pts_errors=sum(abs((t-ts[0])*tb-Fraction(i)/fps)>tb for i,t in enumerate(ts))
    non_increasing=sum(b<=a for a,b in zip(ts,ts[1:]))
    a=run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name','-of','json',path]); audio=bool(json.loads(a.stdout).get('streams')) if a.returncode==0 else False
    dec=run(['ffmpeg','-v','error','-xerror','-i',path,'-map','0:v:0','-map','0:a?','-f','null','-'])
    checks={'dimensions':(s['width'],s['height'])==(width,height),'fps':Fraction(s['avg_frame_rate'])==fps,'frame_count':len(ts)==frames,'cfr_pts':pts_errors==0 and non_increasing==0,'audio_presence':audio or not require_audio,'decode':dec.returncode==0 and not dec.stderr.strip()}
    return {'pass':all(checks.values()),'checks':checks,'observed':{'width':s['width'],'height':s['height'],'fps':s['avg_frame_rate'],'frames':len(ts),'pts_errors':pts_errors,'non_increasing_pts':non_increasing,'has_audio':audio,'codec':s['codec_name'],'decode_exit':dec.returncode}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('path');p.add_argument('--width',type=int,required=True);p.add_argument('--height',type=int,required=True);p.add_argument('--fps',required=True);p.add_argument('--frames',type=int,required=True);p.add_argument('--audio',action='store_true');a=p.parse_args()
    try:r=verify(a.path,a.width,a.height,a.fps,a.frames,a.audio)
    except (ValueError,KeyError,IndexError,OSError,subprocess.TimeoutExpired) as e: print(json.dumps({'error':str(e)},ensure_ascii=False));return 2
    print(json.dumps(r,indent=2));return 0 if r['pass'] else 1
if __name__=='__main__':sys.exit(main())
