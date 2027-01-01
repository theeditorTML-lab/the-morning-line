import sys,time,os;from kit import *;import scenes
out,w,h,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);names=sys.argv[5:] or list(scenes.SC);os.makedirs(out,exist_ok=True)
for n in names:
    p=f'{out}/{n}.png'
    if os.path.exists(p):continue
    t=time.time()
    try:reset();scenes.SC[n]();a=time.time()-t;shoot(p,w,h,spp);print(f'@{n} build {a:.0f} total {time.time()-t:.0f}',flush=True)
    except Exception as e:import traceback;print('@FAIL',n,repr(e),traceback.extract_tb(e.__traceback__)[-1],flush=True)
