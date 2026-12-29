from pathlib import Path
import json,hashlib
root=Path('extracted/resources/runtime')
manifest=json.loads((root/'manifest.json').read_bytes())
assert manifest['bundleId']=='33959264d38f42594f00fcb12fd61aade6f654c973791856dcb3124c43450c2c'
def replace_once(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)
def patch(path,trigger,caps,parser,read,select,open_menu):
    file=root/path
    original=file.read_text()
    entry=next(x for x in manifest['files'] if x['path']==path)
    assert hashlib.sha256(original.encode()).hexdigest()==entry['sha256']
    start=original.index('async smokeTestExclusive(')
    end=original.index('async attachFiles(',start)
    smoke=original[start:end]
    smoke=replace_once(smoke,f'if({trigger})try',f'let smokeFamily;if({trigger})try')
    old=f'{select}(u,"5.6",()=>{open_menu}(t,{trigger}))'
    detect=f'''const labels=[await {trigger}.innerText()];
if(await u.slider.count()===1)labels.push(...await {read}(u.slider));
const versions=new Set(labels.map({parser}).filter(Boolean).map(model=>model.version));
smokeFamily=versions.values().next().value;
if(versions.size!==1||!["6.2","6","5.6"].includes(smokeFamily))
  throw Error("Browser Smoke could not verify the current ChatGPT family. Select 6.2, 6 or 5.6 Sol in the model picker and retry. No message was sent.");
'''
    smoke=replace_once(smoke,'e?.throwIfAborted();','e?.throwIfAborted();\n'+detect)
    smoke=replace_once(smoke,old,old.replace('"5.6"','smokeFamily'))
    smoke=replace_once(smoke,f'modelFamily:{caps}.solAvailable?"5.6":void 0',f'modelFamily:{caps}.solAvailable?smokeFamily:void 0')
    file.write_text(original[:start]+smoke+original[end:])
    entry.update(size=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    print(path,entry['sha256'])
patch('app/browser-helper.cjs','r','n','sr','cr','Pn','We')
patch('app/cli.js','n','r','la','ua','bu','nn')
digest=hashlib.sha256()
for rec in manifest['files']:
    for k in ('path','size','sha256'):
        digest.update(str(rec[k]).encode()+b'\0')
manifest['bundleId']=digest.hexdigest()
(root/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(manifest['bundleId'])
