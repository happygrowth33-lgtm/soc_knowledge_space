from pathlib import Path
import hashlib
def step(x):
    x ^= (x << 13)&0xffffffff
    x ^= (x >> 17)
    return x ^ ((x << 5)&0xffffffff)
with open('stimuli.sha256','w') as sums:
    for seed in range(1,9):
        x=0xbca391ff ^ seed
        path=Path('stimulus_'+str(seed)+'.hex')
        with path.open('w') as out:
            for i in range(4096):
                x=step(x)
                control=x
                data=0
                for j in range(64):
                    x=step(x)
                    data|=x<<(32*j)
                print(f'{control:08x}{data:0512x}',file=out)
        print(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name,file=sums)
