import json, platform, shutil, subprocess
def probe(name, args):
    exe = shutil.which(name)
    if not exe:
        return {"status": "not_detected_on_path"}
    try:
        p = subprocess.run([exe, *args], capture_output=True, text=True, timeout=15, errors="replace")
        return {"exit_code": p.returncode, "output": (p.stdout+p.stderr)[:1500]}
    except Exception:
        return {"status": "probe_failed"}
tools = {"git":["--version"],"node":["--version"],"ffmpeg":["-version"],"blender":["--version"],"hython":["--version"],"nvidia-smi":["--query-gpu=name,memory.total,driver_version","--format=csv"]}
print(json.dumps({"platform":platform.system(),"tools":{k:probe(k,v) for k,v in tools.items()},"note":"PATH detection only; review output for private data before archiving; no model or GPU graphics validation."},ensure_ascii=False,indent=2))

