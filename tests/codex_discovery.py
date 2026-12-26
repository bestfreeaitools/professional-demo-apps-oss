"""Optional local Codex skill discovery. Sends no model requests."""
from pathlib import Path
import json,os,shutil,subprocess,tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)/'demo'
    dest=work/'.agents/skills/professional-demo-apps'
    shutil.copytree(root/'skills'/dest.name,dest)
    home=Path(tmp)/'home'
    home.mkdir()
    env=dict(PATH=os.environ['PATH'],HOME=str(home),CODEX_HOME=str(home))
    p=subprocess.Popen(['codex','app-server'],env=env,cwd=work,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    def send(method,params,i=None):
        msg={'jsonrpc':'2.0','method':method,'params':params}
        if i:msg['id']=i
        print(json.dumps(msg),file=p.stdin,flush=True)
        if i:
            for line in p.stdout:
                obj=json.loads(line)
                if obj.get('id')==i:
                    if 'error' in obj:raise ValueError(obj['error'])
                    return obj['result']
            raise RuntimeError('Disconnected')
    try:
        send('initialize',{'clientInfo':{'name':'pda_test','version':'1.0'}},1)
        send('initialized',{})
        result=send('skills/list',{'cwds':[str(work)],'forceReload':True},2)
        entries=[s for item in result['data'] for s in item['skills'] if s['name']==dest.name]
        print("Discovered:", [s["name"] for s in entries])
        assert any(Path(s['path']).resolve()==dest/'SKILL.md' and s.get('enabled',True) for s in entries)
    finally:
        p.terminate()
        p.wait(timeout=5)
