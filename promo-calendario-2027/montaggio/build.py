import piano,subprocess,sys,os
V='../voce/';C='../clip/';P='../pagine_hd/'
XR={'copertina':420,'gennaio':480,'aprile':600,'agosto':520,'settembre':640,'dicembre':560,'novembre':420}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
def shot(kind,arg,d,ov,out,fmt):
    W,H=(1920,1080) if fmt=='o' else (1080,1920)
    if kind=='fine':
        run(['-loop','1','-t',f'{d:.3f}','-i',f'fine_{fmt}.png','-vf',f'scale={W}:{H},fps=30,fade=t=in:d=0.4,format=yuv420p','-c:v','libx264','-crf','18',out]);return
    if kind=='clip':
        src=C+arg+'.mp4'; f=max(1.0,d/(dur(src)-0.1))
        base=f'setpts={f:.4f}*PTS,fps=30'
        if fmt=='o': vf=f'[0:v]scale=1920:1080,setsar=1,{base}[b]'
        else: vf=f'[0:v]scale=1920:1080,setsar=1,crop=1080:1080:{XR.get(arg,520)}:0,{base},pad=1080:1920:0:420:color=0x0F4419[b]'
        inp=['-i',src]
    else:
        src=P+arg
        if fmt=='o':
            fr=round(d*30); ov=ov.replace('.png','_p.png')
            vf=f"[0:v]scale=-2:2160,pad=3840:2160:(ow-iw)/2:0:color=0x0F4419,zoompan=z='1+0.07*on/{fr}':d={fr}:s=1920x1080:fps=30:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'[b]"
        else: vf=f"[0:v]scale=-2:1080,crop=1080:1080:'(iw-1080)*t/{d:.3f}':0,fps=30,pad=1080:1920:0:420:color=0x0F4419[b]"
        inp=(['-i',src] if fmt=='o' else ['-loop','1','-framerate','30','-i',src])
    run(inp+['-i',ov,'-filter_complex',vf+';[b][1:v]overlay=0:0,format=yuv420p','-t',f'{d:.3f}','-an','-c:v','libx264','-crf','18',out])
def build(fmt,plan,outname):
    os.makedirs('tmp',exist_ok=True); vl=[];al=[]
    for i,(v,gap,shots,sub,cart) in enumerate(plan):
        D=dur(V+v+'.mp3')+gap; fr=round(D*30); D=fr/30
        n=len(shots); parts=[fr//n+(1 if k<fr%n else 0) for k in range(n)]
        for k,((kind,arg),pf) in enumerate(zip(shots,parts)):
            o=f'tmp/{fmt}_{i}_{k}.mp4'; shot(kind,arg,pf/30,f'{fmt}_{v}.png',o,fmt); vl.append(o)
        a=f'tmp/{fmt}_{i}.wav'; run(['-i',V+v+'.mp3','-af',f'aresample=48000,apad,atrim=0:{D:.4f}','-ac','2',a]); al.append(a)
    open('tmp/v.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in vl))
    open('tmp/a.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in al))
    run(['-f','concat','-safe','0','-i','tmp/v.txt','-f','concat','-safe','0','-i','tmp/a.txt','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',outname])
    print(outname,dur(outname))
if __name__=='__main__':
    w=sys.argv[1]
    if w=='o': build('o',piano.O,'../Calendario_diritti_2027_promo_16x9.mp4')
    else: build('r',piano.R,'../Calendario_diritti_2027_reel_9x16.mp4')
