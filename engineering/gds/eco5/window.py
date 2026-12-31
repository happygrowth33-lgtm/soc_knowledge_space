"""Compare the two sequence window checks with the existing function on every legal expected number."""
from variants import *
from concurrent.futures import ThreadPoolExecutor
def check():
    count=0
    limit=128
    for b in range(1,256):
        assert limit==(b+126)%255+1
        for a in range(256):
            x,y=a%128,b%128
            ref=((a-b-int(a<b))&255)<127
            cmp=(x>=y and not(x==127 and y==0)) if (a^b)<128 else ((x+1<y) if a>=128 else (x<y))
            crossed=(a>=b or a<limit) if b>128 else (a>=b and a<limit)
            assert cmp==ref==crossed,(a,b,limit,cmp,ref,crossed)
            count+=1
        limit=limit+1 if limit<255 else 1
    assert limit==128
    print('window pairs',count)
compare="""    // MAX_UNACKED = 127. All three low-bit comparisons can run at once.
    wire [6:0] wa = d_num[6:0], wb = want[6:0];
    wire same_half = wa >= wb && !((&wa) && !(|wb));
    wire next_half = ({1'b0,wa} + 8'd1) < {1'b0,wb};
    wire wrapped = wa < wb;
    wire in_window = (d_num[7] == want[7]) ? same_half : (d_num[7] ? next_half : wrapped);
"""
bound="""    // Track the first excluded number on the 1..255 ring. The lower bound is inclusive.
    logic [7:0] limit;
    always_ff @(posedge clk or negedge rst_n)
        if (!rst_n) limit <= 8'(MAX_UNACKED + 1);
        else if (take) limit <= seq_next(limit);
    wire before_limit = d_num < limit;
    wire at_or_after = d_num >= want;
    wire in_window = want > 8'(255-MAX_UNACKED) ? (at_or_after || before_limit) : (at_or_after && before_limit);
"""
def prep(k,w):
    d=src/k
    if not d.exists():prepare(k)
    f=d/'src/ucie_adapter_rx.sv'
    t=(src/'evt512/src/ucie_adapter_rx.sv').read_text()
    t=t.replace('    assign gap     =', (bound if k=='evtbnd' else compare)+'    assign gap     =').replace("ahead < 8'(MAX_UNACKED)", "in_window")
    f.write_text(t)
    old=(src/'rx512/src'/f.name).read_text()
    (d/'candidate.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),t.splitlines(True),'a/'+f.name,'b/'+f.name)))
    (d/'rtl.json').write_text(json.dumps({a:sha(d/'src'/Path(a).name) for a in json.loads((d/'rtl.json').read_text())},indent=2)+'\n')
    (base/'window'/f'rx{w}.sv').write_text(t.replace('module ucie_adapter_rx',f'module test_rx{w}'))
    run(k)
if __name__=='__main__':
    check()
    (base/'window').mkdir(exist_ok=True)
    for f in ['run.sh','stimulus.py','rx.sv','ucie_adapter_pkg.sv','rx_compare.sv','frozen.txt']:
        shutil.copy(base/'rx'/f,base/'window'/f)
    with ThreadPoolExecutor(2) as pool:list(pool.map(prep,['evtcmp','evtbnd'],[512,1024]))
