import json, subprocess, hashlib, pathlib, tempfile, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
out = Path('v2/silent')
out.mkdir(exist_ok=True)
def run(*args):
    subprocess.run(args,check=True)
def probe(p):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type,width,height','-of','json',p]))
def render(item):
    i,ident,digest,name=item
    dst=out/(name+'.mp4')
    if dst.exists(): return
    with tempfile.TemporaryDirectory() as folder:
        try:
            if i<16:
                src=Path(folder)/'source'
                run('gdown','--no-cookies','--quiet','-O',src,'https://drive.google.com/uc?id='+ident)
                with src.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==digest
            else: src=Path(ident)
            info=probe(src)
            seconds=float(info['format']['duration'])
            if i>=8 and i<16:
                vf="fps=30,scale=w='min(1920,iw)':h='min(1080,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1"
                rate=str(min(5500,int(680000/seconds)))+'k'
                quality=['-crf','19','-maxrate',rate,'-bufsize',rate,'-preset','veryfast']
            else:
                assert info['streams'][0]['height']==438
                vf='drawbox=x=0:y=402:w=290:h=36:color=0x172027:t=fill,drawtext=font=DejaVu Sans:text=SceneVLA   /   '+('First Person' if i in (0,2,4,17) else 'World')+':fontsize=18:fontcolor=white:x=12:y=411'
                if i in (0,2,4,17):
                    vf+=',drawbox=x=640:y=402:w=290:h=36:color=0x172027:t=fill,drawtext=font=DejaVu Sans:text=SceneVLA   /   World:fontsize=18:fontcolor=white:x=652:y=411'
                quality=['-crf','16','-preset','veryfast']
            tmp=Path(folder)/'result.mp4'
            run('ffmpeg','-v','error','-nostdin','-i',src,'-map','0:v:0','-an','-sn','-dn','-map_metadata','-1','-map_chapters','-1','-vf',vf,'-c:v','libx264','-threads','2','-pix_fmt','yuv420p',*quality,'-movflags','+faststart',tmp)
            data=probe(tmp)
            assert [s['codec_type'] for s in data['streams']]==['video']
            assert abs(seconds-float(data['format']['duration']))<0.15 and tmp.stat().st_size < 96000000
            tmp.replace(dst)
            print('verified video only', name, seconds,dst.stat().st_size,flush=True)
        except Exception as e: print('FAILED',name,str(e)[:165],flush=True)
jobs=[[0,"1MLCsh7K_Db_dFq_SjuGz4TbNWApSu3dB","c42e689d5e8e728bf253d082d9f45ee0c30a76abfb0905d756f9e3f0414e161b","lower-onboard"],[1,"1qUknQRd76niq4JzCpRF_TvjsgCpDrhQm","f20b9a517d7f090b336e2f226a4a47b93584a749f036a0146c6dcd1164716b9b","upper-comparison"],[2,"1VG1uKRGptu2n6t_DgNsCZoBdtXnJTG1y","30322229de997d2451f05df5b52ba9ef3eae9e27501e9ce6e3754bfc1c6d3e8f","upper-onboard"],[4,"10nug4JZn5RSYOBgAPQLzIb7t0_vnvYq9","09a676c0a58f0720b332b78f0115c09f5e02599cc655cc6ef66f583c985c27ef","right-onboard"],[8,"1ck7ZKCDHL1EgU4ytOcMfp814lKGn4aDY","cb1d945e49e7bc1ff465c11f3f23a2a334a948bb0647b5e743bea69e297aa655","gate-through"],[9,"17Qxg-39yfD2StWuNkdKeiCEaZ9Jb0F8_","ff7f68802ba273983a4fc793fd721a1757752100fc967984ed63dabf59586415","gate-over"],[10,"13b0VLhe1WIhrjFXKvibFskxM0tajkJda","dfa38c068b11c72eb641ae0ca6ff76f178089059d679d222e39075ad5eb29861","shelf"],[11,"1_AsjWJ3NOgOdffLNbxXpA43WKlgwNm-T","3f3bb4e07c55c86cef43f8fe286053eb06e771ae20494c2804b2ad3fd50cbcd4","home"],[12,"1nZlUoUmAsyEbBzVbX9yt5BMuXaD-_OZb","b9ad6d5b56d47c15297d02c8d698cdc5ecc7404e461af571491d0ad0b6f86a54","approach"],[13,"16ndn1qbN51dv-jR19bCM1lxVYWEXCRoc","a4fd70f4f16dd6a5b18d1063390b6fd171a75cd92f9f07ea8807e1a9b00eb2d9","warehouse-tour"],[14,"1VuGlxFpoJaStbaYHeA7B86HZ_AVrT9Qt","86942e64ee7e6d20e56ef651f36051bb3c093dffad952d8e45c982dcb68dae8f","mocap-one"],[15,"1Bm1G3amTup4h5GnTpJcow5wkGKHKAzJ8","4be3cfdab2b293af6402bf14bacdb214013bb52e12574cbfa14dddf7bf58a9e4","mocap-two"]]
jobs+= [(16,'assets/media/original-gate-comparison.mp4','','lower-comparison'),(17,'assets/media/warehouse-dronevln.mp4','','blue-onboard'),(18,'assets/media/warehouse-gate-comparison.mp4','','blue-comparison')]
jobs+= [(19,str(p),'',p.stem) for p in sorted(Path('v2/replays').glob('*.mp4'))]
with ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(render,jobs))

manifest = {p.name: [subprocess.check_output(['git','hash-object',p],text=True).strip(), p.stat().st_size, probe(p)] for p in out.glob('*.mp4')}
Path('silent-checks.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Total verified files',len(manifest))
