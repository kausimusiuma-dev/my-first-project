# Cuts the Shorts audio from the final episode mix. Usage: python3 saud.py cfg.json episode.mp4 silent.mp4 out.mp4
import json,subprocess,sys
cfg,mix,vid,out=sys.argv[1:5]
r=json.load(open(cfg))['ranges'];f=[];lab=[]
for i,(a,b) in enumerate(r):
    d=b-a;f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06[a{i}]");lab.append(f"[a{i}]")
fc=";".join(f)+";"+"".join(lab)+f"concat=n={len(r)}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-y","-v","error","-i",mix,"-i",vid,"-filter_complex",fc,"-map","1:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],check=True)
