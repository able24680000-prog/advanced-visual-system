import ctypes as C, os
os.environ.setdefault('EGL_PLATFORM','surfaceless')
E=C.CDLL('libEGL.so.1'); G=C.CDLL('libGL.so.1')
def fn(lib,n,ret,args):
 f=getattr(lib,n); f.restype=ret; f.argtypes=args; return f
p=C.c_void_p;i=C.c_int;u=C.c_uint
get=fn(E,'eglGetDisplay',p,[p]); init=fn(E,'eglInitialize',u,[p,C.POINTER(i),C.POINTER(i)]); err=fn(E,'eglGetError',i,[])
d=get(None); a=i();b=i(); print('display',d,'init',init(d,C.byref(a),C.byref(b)),a.value,b.value,hex(err()))
bind=fn(E,'eglBindAPI',u,[u]);print('bind',bind(0x30a2),hex(err()))
choose=fn(E,'eglChooseConfig',u,[p,C.POINTER(i),C.POINTER(p),i,C.POINTER(i)])
attrs=(i*13)(0x3033,1,0x3040,8,0x3024,8,0x3023,8,0x3022,8,0x3021,8,0x3038);cfg=p();n=i();print('config',choose(d,attrs,C.byref(cfg),1,C.byref(n)),n.value,hex(err()))
ctx=fn(E,'eglCreateContext',p,[p,p,p,C.POINTER(i)])(d,cfg,None,(i*5)(0x3098,3,0x30fb,3,0x3038));print('ctx',ctx,hex(err()))
surf=fn(E,'eglCreatePbufferSurface',p,[p,p,C.POINTER(i)])(d,cfg,(i*5)(0x3057,640,0x3056,360,0x3038));print('surf',surf,hex(err()))
print('current',fn(E,'eglMakeCurrent',u,[p,p,p,p])(d,surf,surf,ctx),hex(err()))
s=fn(G,'glGetString',C.c_char_p,[u]);print([s(v) for v in [0x1f00,0x1f01,0x1f02,0x8b8c]])
import pathlib, subprocess, sys, hashlib
from PIL import Image
W,H=640,360
S=C.c_char_p; I=C.POINTER(i); U=C.POINTER(u)
def g(n,ret,*args):return fn(G,n,ret,list(args))
create=g('glCreateShader',u,u); source=g('glShaderSource',None,u,i,C.POINTER(S),I); compile=g('glCompileShader',None,u); getiv=g('glGetShaderiv',None,u,u,I); log=g('glGetShaderInfoLog',None,u,i,I,p)
def shader(kind,code):
 s=create(kind);b=S(code);source(s,1,C.byref(b),None);compile(s); ok=i();getiv(s,0x8b81,C.byref(ok));
 if not ok.value:
  buf=C.create_string_buffer(8192);log(s,8192,None,buf);raise RuntimeError(buf.value)
 return s
v=shader(0x8b31,b'#version 330 core\nvoid main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}')
f=shader(0x8b30,pathlib.Path(__file__).with_name('luoshu.frag').read_bytes());prog=g('glCreateProgram',u)();attach=g('glAttachShader',None,u,u);attach(prog,v);attach(prog,f);g('glLinkProgram',None,u)(prog);ok=i();g('glGetProgramiv',None,u,u,I)(prog,0x8b82,C.byref(ok));assert ok.value
vao=u();g('glGenVertexArrays',None,i,U)(1,C.byref(vao));g('glBindVertexArray',None,u)(vao);g('glUseProgram',None,u)(prog);g('glViewport',None,i,i,i,i)(0,0,W,H)
loc=g('glGetUniformLocation',i,u,S);g('glUniform2f',None,i,C.c_float,C.c_float)(loc(prog,b'res'),W,H);ut=loc(prog,b't');settime=g('glUniform1f',None,i,C.c_float);draw=g('glDrawArrays',None,u,i,i);read=g('glReadPixels',None,i,i,i,i,u,u,p);buf=C.create_string_buffer(W*H*3)
def frame(t):
 settime(ut,t);draw(4,0,3);read(0,0,W,H,0x1907,0x1401,buf);return Image.frombytes('RGB',(W,H),buf.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
root=pathlib.Path(__file__).parent
if '--preview' in sys.argv:frame(.25).save(root/'preview.png');sys.exit(0)
import json,time
start=time.time(); hashes=[]; out=root/'luoshu_shader_test.mp4';proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(out)],stdin=subprocess.PIPE)
for j in range(72):
 im=frame(j/72);raw=im.tobytes();hashes.append(hashlib.sha256(raw).hexdigest());proc.stdin.write(raw)
proc.stdin.close();assert proc.wait()==0
(root/'frame_hashes.json').write_text(json.dumps({'frames':72,'resolution':[W,H],'fps':24,'unique':len(set(hashes)),'hashes':hashes,'elapsed_s':time.time()-start},indent=2))
print('render seconds',time.time()-start)
