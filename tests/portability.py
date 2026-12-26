"""Install into disposable projects with an existing Skills CLI. No API keys needed."""
import tempfile,shutil,os,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/'skills/professional-demo-apps'
cli=os.environ.get('PDA_SKILLS_CLI') or shutil.which('skills')
if not cli:sys.exit('Provide PDA_SKILLS_CLI pointing to the skills executable')
def snapshot(path):
    return {f.relative_to(path):f.read_bytes() for f in path.rglob('*') if f.is_file()}
def run(path):
    return subprocess.check_output([sys.executable,'-I',path/'scripts/workflow.py',path/'assets/garage.json'],cwd=path,timeout=10)
for agent,folder in [('codex','.agents'),('claude-code','.claude'),('cursor','.agents')]:
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)/'test project'
        work.mkdir()
        env=dict(PATH=os.environ['PATH'],HOME=tmp,DISABLE_TELEMETRY='1',DO_NOT_TRACK='1')
        subprocess.run([cli,'add',str(src),'-a',agent,'--copy','-y'],env=env,cwd=work,check=True,timeout=45,stdout=subprocess.DEVNULL)
        dest=work/folder/'skills'/src.name
        assert not any(f.is_symlink() for f in work.rglob('*'))
        assert snapshot(src)==snapshot(dest)
        assert run(src)==run(dest)
        print(agent,'PASS',len(snapshot(dest)),'files, identical review')
