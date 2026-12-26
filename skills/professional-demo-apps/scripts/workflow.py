"""Read a project brief, check its consistency and print a local handoff."""
import argparse
import re
from urllib.parse import urlsplit
from pathlib import Path
import json
import sys

MODULES = ('scope','discovery','research','competitors','requirements','architecture',
           'design','build','data','qa','handoff','feedback')
WIDTHS = [1440,1366,1024,768,390,360]

def need(condition, message):
    if not condition:
        raise ValueError(message)

def fields(obj, names):
    need(isinstance(obj,dict), 'expected an object')
    for k in names.split():
        need(isinstance(obj.get(k),str) and obj[k].strip(), 'missing text: '+k)

def items(obj, key, required):
    val=obj.get(key)
    need(isinstance(val,list) and val, 'expected nonempty list: '+key)
    for row in val:
        fields(row,required)
    return val

def unique(rows,key):
    values=[r[key].strip().casefold() for r in rows]
    need(len(set(values))==len(values),'duplicate '+key)

def strict_object(pairs):
    result={}
    for key,value in pairs:
        need(key not in result,'duplicate JSON key')
        result[key]=value
    return result

def reject_constant(value):
    raise ValueError('invalid JSON constant')

def review(d, through='feedback'):
    fields(d,'project locale')
    report={}
    for stage in MODULES:
        if stage=='scope':
            need(d.get('synthetic') is True,'fictional data declaration required')
            report[stage]=dict(project=d['project'],locale=d['locale'],operations='report only')
        elif stage=='discovery':
            if 'ideas' not in d and through!='discovery' and d.get('selected'):
                rows=[{'name':d['selected']}]
                report[stage]='Skipped for user-selected niche'
                continue
            rows=items(d,'ideas','name buyer pain concept source risk')
            need(len(rows)==10,'exactly ten ideas required')
            unique(rows,'name')
            scores=[]
            for row in rows:
                s=row.get('ratings')
                need(isinstance(s,list) and len(s)==7 and all(type(n)==int and 1<=n<=5 for n in s),'seven integer ratings from 1 to 5')
                scores.append(dict(name=row['name'],score=sum(s)))
            report[stage]=sorted(scores,key=lambda r:-r['score'])
        elif stage=='research':
            fields(d,'selected')
            need(d['selected'] in [r['name'] for r in rows],'select a listed niche')
            research=items(d,'research','claim source basis')
            need(all(r['basis'] in ('fact','assumption','fixture') for r in research),'unknown evidence basis')
            for r in research:
                if r['basis']=='fact':
                    from datetime import date
                    fields(r,'date')
                    need(re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', r['date']), 'use YYYY-MM-DD')
                    date.fromisoformat(r['date'])
                    url=urlsplit(r['source'])
                    need(url.hostname and url.username is None and not re.search(r'[\s\\\x00-\x1f]',r['source']), 'invalid source URL')
                    _=url.port
                    need(r['source'].startswith(('https://','http://')),'provide a factual source URL')
            report[stage]=dict(niche=d['selected'],evidence=research)
        elif stage=='competitors':
            report[stage]=items(d,'alternatives','name gap source')
        elif stage=='requirements':
            requirements=items(d,'requirements','id actor goal acceptance')
            unique(requirements,'id')
            report[stage]=requirements
        elif stage=='architecture':
            flows=items(d,'flows','requirement screen start end exception')
            need({r['id'] for r in requirements}=={f['requirement'] for f in flows},'unmapped requirement or flow')
            need(all(f['start'].strip().casefold()!=f['end'].strip().casefold() for f in flows),'transition must change state')
            report[stage]=flows
        elif stage=='design':
            fields(d['design'],'keyboard mobile status')
            report[stage]={**d['design'],'target_widths':WIDTHS}
        elif stage=='build':
            report[stage]='Prepare a static HTML/CSS/JS prototype for '+d['selected']+'. Use fictional records and resettable local state. Implement '+', '.join(dict.fromkeys(f['screen'] for f in flows))+'. Check all acceptance criteria. No remote operations. Obtain build authority separately.'
        elif stage=='data':
            records=items(d,'records','id status')
            unique(records,'id')
            counts={}
            states={f[k] for f in flows for k in ('start','end')}
            for r in records:
                need(r['status'] in states,'unknown record state')
                counts[r['status']]=counts.get(r['status'],0)+1
            report[stage]=dict(total=len(records),counts=counts)
        elif stage=='qa':
            checks=items(d,'checks','requirement result')
            need({c['requirement'] for c in checks}=={r['id'] for r in requirements},'QA coverage mismatch')
            for c in checks:
                need(c['result'] in ('PASS','FAIL','NOT VERIFIED'),'unknown QA status')
                if c['result']!='NOT VERIFIED':
                    fields(c,'evidence')
            report[stage]=checks
        elif stage=='handoff':
            report[stage]=dict(local_summary='all reported checks passed' if all(c['result']=='PASS' for c in checks) else 'review outstanding checks',remote_permission=False,limitations=d['limitations'])
            fields(d,'limitations')
        else:
            updates=d.get('feedback',[])
            need(isinstance(updates,list),'feedback must be a list')
            for issue in updates:
                fields(issue,'requirement observation retest')
                need(issue['requirement'] in {r['id'] for r in requirements},'unknown feedback requirement')
                need(issue.get('priority') in ('P0','P1','P2','P3'),'invalid priority')
            report[stage]=sorted(updates,key=lambda i:i['priority'])
        if stage==through:
            return report
    raise ValueError('unknown module')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('brief',type=Path)
    parser.add_argument('--through',choices=MODULES,default='feedback')
    args=parser.parse_args()
    try:
        print(json.dumps(review(json.loads(args.brief.read_text(encoding='utf-8-sig'),object_pairs_hook=strict_object,parse_constant=reject_constant),args.through),indent=2))
    except (ValueError,KeyError,TypeError,OSError,RecursionError) as exc:
        sys.exit('Check brief: '+str(exc))
