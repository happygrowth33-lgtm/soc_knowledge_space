"""Export the English package browser and the LLM wiki from the same SQL views."""
import json
from pathlib import Path
from .model import ROOT, WIKI, query, csv_text

GDS = 'https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/'


def payload(db):
    tables = {
        'package':'ppa_package','totals':'ppa_package_totals','dies':'ppa_die_totals ORDER BY die DESC',
        'functions':'ppa_function_totals ORDER BY die,die_cells DESC',
        'blocks':'ppa_block_status ORDER BY block','placements':'ppa_placement ORDER BY die,block',
        'parents':'ppa_parent_context ORDER BY block,parent,requirement',
        'links':'ppa_link ORDER BY block,requirement,rtl','profiles':'ppa_requirement ORDER BY id',
        'plans':'ppa_plan ORDER BY requirement,role,plan','children':'ppa_child ORDER BY parent,child',
        'files':'ppa_input ORDER BY block,path','stages':'ppa_stage ORDER BY block,phase',
        'corners':'ppa_corner ORDER BY block,corner','ram':'ppa_memory ORDER BY block,basis,name,bits',
        'memory':'ppa_memory_totals ORDER BY die','excluded':'ppa_exclusion ORDER BY name',
        'gaps':'ppa_gap_estimate ORDER BY die DESC,id','suggestions':'ppa_candidate ORDER BY gap',
        'changes':'ppa_change_delta ORDER BY id','impact':'ppa_impact ORDER BY change_id,requirement',
        'builds':'ppa_build ORDER BY block,id','trials':'ppa_trial ORDER BY build,corner',
        'coverage':'ppa_build_requirement ORDER BY build,requirement',
        'power':'ppa_power_sample ORDER BY record_key'
    }
    return {k:query(db,'SELECT * FROM '+source) for k,source in tables.items()}


def render(d):
    raw = json.dumps(d,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<',r'\u003c')
    return Path(__file__).with_name('portal.html').read_text().replace('__PPA__',raw)


def docs(db,d):
    rev=d['package'][0]['design_commit']
    url=GDS+rev+'/'
    summary = ['# Physical design and PPA · V10.1','',
       '[English dashboard](../../physical.html) · [SQL](../../db/physical_queries.sql) · '
       '[Block inventory](inventory.csv) · [Gaps](gaps.csv) · [Changes](changes.csv) · [LLM wiki](../LLM.md)','',
       f"Design snapshot [{rev[:10]}]({url}README.md) · [Selected runs]({url}tools/block_status/stages.json) · "
       f"[Placement quantities]({url}results/floorplan_check.json) · [Accounting method](../../physical/README.md)",'',
       f"**{d['totals'][0]['standard_cells']:,} reported standard cells** across the six logic dies. "
       "These projections use block results at different stages of the predictive ASAP7 flow. "
       "The totals exclude uncounted work and memory array internals.",'',
       '| Die | Copies | Count per die | Package cells | Leaf macros per die | Area of reported standard cells per die | Gaps |',
       '|---|---:|---:|---:|---:|---:|---:|']
    out={}
    for r in d['dies']:
        k=r['die']
        summary.append(f"| [{r['title']}]({k}.md) | {r['copies']} | {r['die_cells']:,} | {r['package_cells']:,} | "
                       f"{r['leaf_macros']:,} | {r['known_cell_um2']/1e6:.3f} mm²"
                       f"{' (partial)' if r['missing_areas'] else ''} | {r['gaps']} |")
        lines=[f"# {r['title']}",'',
          f"[Package](index.md) · [Explore the die](../../physical.html#die/{k}) · [All stages](stages.csv)",'',
          f"**{r['die_cells']:,} cells per die** · {r['copies']} copies · {r['outline_mm2']:.1f} mm² outline per die. "
          "Only the block’s own standard cells enter the sum.",'',
          '| Function | Cells per die | Package cells |','|---|---:|---:|']
        for g in d['functions']:
            if g['die']==k:
                lines.append(f"| {g['function']} | {g['die_cells']:,} | {g['package_cells']:,} |")
        lines+=['','## Counted blocks','',
          '| Block | Stage | Cells each | Copies | Die subtotal | Leaf macros each | Inputs | Trace |',
          '|---|---|---:|---:|---:|---:|---|---|']
        for b in query(db,"SELECT * FROM ppa_inventory WHERE die='"+k+"' ORDER BY die_cells DESC"):
            lines.append(f"| [{b['block']}](../trace/{b['target']}.md) | {b['stage']} | "
                         f"[{b['cells']:,}]({url}{b['report']}) | {b['per_die']:,} | {b['die_cells']:,} | "
                         f"{b['leaf_macros']} | {b['freshness']} | [PPA](../../physical.html#block/{b['design_key']}) |")
        lines+=['','## Outside the totals','',
           'The requirement links below are suggestions for reviewing coverage. Area budgets can contain RAM.', '',
           '| Planned scope | Copies | Budget per unit | Review candidate |','|---|---:|---:|---|']
        for x in d['gaps']:
            if x['die']!=k:
                continue
            a=next(a for a in d['suggestions'] if a['gap']==x['id'])
            lines.append(f"| {x['title']} | {x['copies']} | "
                         + (f"{x['budget_mm2']} mm²" if x['budget_mm2'] else "Unknown")
                         + f" | [{a['requirement']}](../../sdd.html#{a['requirement']}) · "
                         f"[{a['plan']}](../microarchitecture/{a['plan']}.md) |")
        out[WIKI/(k+'.md')]='\n'.join(lines)+'\n'
    missing = query(db, 'SELECT * FROM ppa_mapping_coverage WHERE linked_ips=0 ORDER BY die,block')
    summary+=['','## Requirement coverage','',
       f"Of the {len(d['placements'])} die and block pairs, {len(missing)} lack a recorded block-level IP link. "
       f"{sum(row['parent_only_ips']>0 for row in missing)} of those have context through a containing block. "
       "Parent links carry no acceptance credit. See the [mapping audit](mapping.csv) and [recorded paths](trace.csv).",
       '','## Memory coverage','']
    for m in d['memory']:
        summary.append(f"- {m['die'].title()} · {m['basis']} · {m['units']:,} units · {m['bits_per_die']:,} bits per die.")
    summary+=['','Keep the NPU macro capacity separate from the HBF logical RAM capacity. Neither includes HBM or NAND storage.',
      '', '## ECO comparisons', '',
      'A requirement linked to a change can be a regression target. This relationship alone cannot attribute an area increase to that requirement.','']
    for x in d['changes']:
        delta = (f"{x['delta_instances']:+,} routed instances and {x['delta_um2']:+g} µm² outline"
                 if x['delta_instances'] is not None else 'No comparable pair of routed builds')
        summary.append(f"- [{x['id']}](../../physical.html#change/{x['id']}) · {x['block']} · "
                       f"{x['before_id']} → {x['after_id']} · {delta}.")
    summary+=['','## Coverage limits','']
    summary.extend(f"- {x['name']} · {x['scope']}" for x in d['excluded'])
    summary+=['',f"[LVS limitations]({url}docs/parts/gds_section.md) · GDS availability and DRC alone cannot establish signoff."]
    out[WIKI/'index.md']='\n'.join(summary)+'\n'
    return out


def outputs(db):
    d=payload(db)
    out=docs(db,d)
    out[ROOT/'physical.html']=render(d)
    for name,source in [('inventory','ppa_inventory ORDER BY die,die_cells DESC'),
                        ('mapping','ppa_mapping_coverage ORDER BY die,block'),
                        ('stages','ppa_stage ORDER BY block,phase'),
                        ('gaps','ppa_gap_estimate ORDER BY die,id'),
                        ('changes','ppa_change_trace ORDER BY id,requirement'),
                        ('trace','ppa_trace ORDER BY id,block,plan,rtl')]:
        out[WIKI/(name+'.csv')]=csv_text(query(db,'SELECT * FROM '+source))
    return out
