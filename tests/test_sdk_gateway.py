"""Opt-in SDK 0.8 integration acceptance against the production Reader CLI.
Uses synthetic profiles/documents; no graphical windows, provider login or network AI.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import argparse,json,os,shutil,subprocess,tempfile,threading,time,urllib.request,urllib.error

ROOT=Path(__file__).resolve().parents[1]
from test_cymcp import Lines
class Endpoint:
    def __init__(self,value):self.value=value;self.session=None;self.counter=1;self.lock=threading.Lock()
    def post(self,message,access='read',mcp=False):
        headers={'Content-Type':'application/json'}
        if self.value['requireToken']:headers['Authorization']='Bearer '+self.value[access+'Token']
        if mcp and self.session:headers.update({'Mcp-Session-Id':self.session,'MCP-Protocol-Version':'2025-11-25'})
        request=urllib.request.Request(self.value['mcpUrl' if mcp else 'url'],json.dumps(message,ensure_ascii=False).encode(),headers)
        try:reply=urllib.request.urlopen(request,timeout=25)
        except urllib.error.HTTPError as error:reply=error
        with reply:
            data=reply.read();return (json.loads(data) if data else None),reply.status,reply.headers
    def raw(self,name,args=None,access='read'):
        data,status,_=self.post({'method':'invoke','name':name,'arguments':args or {}},access)
        assert status==200,(status,data);return data
    def rpc(self,method,params,access='read',notification=False):
        with self.lock:self.counter+=1;number=self.counter
        message={'jsonrpc':'2.0','method':method,'params':params}
        if not notification:message['id']=number
        data,status,headers=self.post(message,access,True)
        assert status in (200,202),(status,data)
        if method=='initialize':self.session=headers.get('Mcp-Session-Id')
        return data
    def tool(self,name,args=None,access='read',error=False):
        response=self.rpc('tools/call',{'name':name,'arguments':args or {}},access)
        if error:return response
        assert 'result' in response,response
        result=response['result'];assert not result.get('isError',False),result
        return result.get('structuredContent',result)
    def resource(self,uri,access='read'):
        result=self.tool('cy_resources_read',{'uri':uri},access)
        body=result['contents'][0]['text']
        try:manifest=json.loads(body)
        except json.JSONDecodeError:return body
        if not isinstance(manifest,dict) or manifest.get('type')!='cymcp.resource.v1':return body
        chunks=[];cursor=manifest['firstUri']
        while cursor:
            part=self.tool('cy_resources_read',{'uri':cursor},access);chunks.append(part['contents'][0]['text']);cursor=part.get('_meta',{}).get('com.cymcp/chunk',{}).get('nextUri')
        return ''.join(chunks)

@contextmanager
def service(cli,folder,settings=None):
    folder.mkdir(parents=True,exist_ok=True);config=folder/'settings.json';descriptor=folder/'connection.json'
    docs=folder/'Documentation';(docs/'DocData').mkdir(parents=True)
    for name in ['DocAI.md','Documentation.html','DocData/manifest.json']:shutil.copyfile(ROOT/'Documentation'/name,docs/name)
    values={'documentationDirectory':str(docs),'durableJobBytes':2*1024**3,**(settings or {})};config.write_text(json.dumps(values),encoding='utf-8')
    app=subprocess.Popen([str(cli),'--data-dir',str(folder/'profile'),'--config',str(config),'serve','--descriptor',str(descriptor)],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    try:
        deadline=time.monotonic()+25
        while not descriptor.is_file():
            if app.poll() is not None:raise AssertionError(app.stderr.read().decode(errors='replace'))
            if time.monotonic()>deadline:raise TimeoutError('Reader service descriptor')
            time.sleep(.02)
        endpoint=Endpoint(json.loads(descriptor.read_text(encoding='utf-8')))
        endpoint.rpc('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'Reader SDK acceptance','version':'0.1.12'}})
        yield endpoint,config
    finally:
        app.stdin.close()
        try:app.wait(timeout=25)
        except subprocess.TimeoutExpired:app.kill();app.wait();raise
        errors=app.stderr.read().decode(errors='replace');app.stderr.close();assert app.returncode==0,errors
        assert not descriptor.exists()

def exercise(cli,folder,code_mode):
    checks=[]
    with service(cli,folder,{'codeMode':code_mode,'codeModeWorkers':4}) as (ep,config):
        tools=ep.rpc('tools/list',{})['result']['tools'];names={t['name'] for t in tools}
        assert len(names)==(6 if code_mode else 5) and ('cy_tools_execute' in names)==code_mode,names
        assert 'reader://documentation/ai' not in json.dumps(tools) and 'Complete CyCodeReader manual' not in json.dumps(tools)
        categories=ep.tool('cy_tools_search',{'view':'categories'});assert categories['total_functions']==22,categories
        assert sum(c['functions'] for c in categories['categories'])==22
        assert {'documents','jobs','resources','automation','plugins'}<={c['name'] for c in categories['categories']}
        selected=ep.tool('cy_tools_search',{'category':'documents','query':'read'});assert selected['tools'] and all(x['name'].startswith('documents.') for x in selected['tools'])
        schema=ep.tool('cy_tools_describe',{'name':'documents.read'});assert schema['inputSchema']['type']=='object'
        catalog=[];cursor=None
        while True:
            page=ep.tool('cy_tools_search',{'cursor':cursor} if cursor else {});catalog+=page['tools'];cursor=page.get('nextCursor')
            if not cursor:break
        assert len(catalog)==22 and len({tool['name'] for tool in catalog})==22
        checks.append('five/six bootstrap tools, paged discovery, category counts/filtering and schema-on-demand')
        index=ep.tool('cy_tools_search',{'view':'documentation'});assert index['total_documents']==4,index
        ai=ep.tool('cy_tools_search',{'view':'documentation','kind':'ai'})['documentation'];assert len(ai)==1 and ai[0]['readable']
        assert 'CyCodeReader' in ep.resource(ai[0]['uri'])
        manual=json.loads(ep.resource('reader://documentation/manual'));assert len(manual['pages'])>=100
        checks.append('lazy AI guide, complete paged bilingual CyDoc resource and discoverable reader links')
        first=ep.tool('cy_tools_call',{'name':'documents_new','arguments':{}});assert first['id']
        for _ in range(3):ep.raw('documents_new')
        assert ep.raw('automation_status')['codeMode']==code_mode
        ep.raw('documents_read',{'id':first['id']})
        denied=ep.tool('cy_tools_call',{'name':'documents.replace','arguments':{}},error=True);assert 'error' in denied or denied.get('result',{}).get('isError'),denied
        count=len(ep.raw('documents_list')['documents'])
        failed=ep.tool('cy_tools_call',{'name':'documents.new','arguments':{},'grep':{'text':'id','limit':0}},error=True)
        assert failed.get('result',{}).get('isError') or 'error' in failed
        assert len(ep.raw('documents_list')['documents'])==count
        checks.append('canonical calls, legacy aliases and schema/grep validation before mutations')
        page=ep.tool('cy_tools_call',{'name':'documents.list','arguments':{},'grep':{'text':'"id"','limit':1,'context_lines':1}})
        assert page['matches'] and 'before' in page['matches'][0] and 'after' in page['matches'][0],page
        before=ep.raw('jobs_list')['total'];uri=page['resource']['uri'];matches=list(page['matches']);cursor=page.get('nextCursor');pages=1
        while cursor:
            page=ep.tool('cy_resources_grep',{'uri':uri,'text':'"id"','limit':1,'context_lines':1,'cursor':cursor});matches+=page['matches'];cursor=page.get('nextCursor');pages+=1
            assert pages<30
        assert len(matches)>=4 and pages>1 and ep.raw('jobs_list')['total']==before
        checks.append('native result grep with context/pagination and no command replay')
        with ThreadPoolExecutor(max_workers=8) as pool:
            replies=list(pool.map(lambda _:ep.raw('documents_list'),range(16)))
        assert all(len(value['documents'])==4 for value in replies)
        checks.append('16 concurrent HTTP reads on the same host')
        environment={k:v for k,v in os.environ.items() if k not in ('LOCALAPPDATA','XDG_DATA_HOME')}
        relay=subprocess.run([str(cli),'--connect',ep.value['mcpUrl'],'invoke','documents_list'],capture_output=True,encoding='utf-8',env=environment,timeout=20)
        assert relay.returncode==0 and len(json.loads(relay.stdout)['documents'])==4,relay.stderr
        with Lines([cli,'--connect',ep.value['mcpUrl'],'mcp']) as proxy:
            proxy.call({'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'Reader proxy test','version':'1'}}},True)
            visible=proxy.call({'method':'tools/list'},True)['result']['tools'];assert {t['name'] for t in visible}==names
            result=proxy.call({'method':'tools/call','params':{'name':'cy_tools_call','arguments':{'name':'documents.list','arguments':{}}}},True)['result']
            assert not result.get('isError') and len(result['structuredContent']['documents'])==4,result
            if code_mode:
                chained=proxy.call({'method':'tools/call','params':{'name':'cy_tools_execute','arguments':{'code':"return (await tools.call('documents.list',{})).documents.length;"}}},True)['result']
                assert not chained.get('isError') and chained['structuredContent']['result']==4,chained
        checks.append('CLI address-only connection and native MCP relay execute on the original host')
        if code_mode:
            chain=ep.tool('cy_tools_execute',{'code':"const d=await tools.call('documents.new',{}); const changed=await tools.call('documents.replace',{id:d.id,expectedRevision:d.revision,text:input.text}); const read=await tools.call('documents.read',{id:d.id}); return {id:read.id,text:read.text,revision:read.revision};",'input':{'text':'const été = "文 😀";\n'}})
            assert chain['calls']==3 and chain['result']['text']=='const été = "文 😀";\n',chain
            absent=ep.tool('cy_tools_execute',{'code':'return [typeof process,typeof require,typeof Deno,typeof std,typeof os];'});assert absent['result']==['undefined']*5
            source="const results=await Promise.all([tools.call('documents.list',{}),tools.call('automation.status',{}),tools.call('jobs.list',{})]); return {documents:results[0].documents.length,sdk:results[1].version};"
            with ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(lambda _:ep.tool('cy_tools_execute',{'code':source}),range(4)))
            assert all(item['calls']==3 and item['result']['sdk']=='0.8.0' for item in results)
            count=len(ep.raw('documents_list')['documents'])
            failed=ep.tool('cy_tools_execute',{'code':"await tools.call('documents.new',{}); throw new Error('after mutation');"},error=True)
            assert failed.get('result',{}).get('isError') or 'error' in failed
            assert len(ep.raw('documents_list')['documents'])==count+1
            checks.append('embedded JS chain, Unicode, parallel VMs/Promise.all, no OS APIs and no mutation replay after errors')
            # Native MCP cancellation travels through the same session and bound registry.
            with ThreadPoolExecutor(max_workers=1) as pool:
                with ep.lock:request_id=ep.counter+1
                pending=pool.submit(ep.tool,'cy_tools_execute',{'code':'while(true) {}'},'read',True)
                time.sleep(.2);ep.rpc('notifications/cancelled',{'requestId':request_id,'reason':'synthetic cancellation'},notification=True)
                response=pending.result(timeout=10)
            assert 'cancel' in json.dumps(response).lower(),response
            checks.append('MCP cancellation reaches embedded execution')
    return {'codeMode':code_mode,'checks':checks,'passed':True}

def profiles(cli,folder):
    with service(cli,folder,{'accessProfile':'protected','codeMode':False}) as (ep,_):
        denied=ep.tool('cy_tools_call',{'name':'documents.new','arguments':{}},error=True)
        assert 'AccessDenied' in json.dumps(denied),denied
        created=ep.tool('cy_tools_call',{'name':'documents.new','arguments':{}},'edit');assert created['id']
        page=ep.tool('cy_tools_call',{'name':'documents.list','arguments':{},'grep':{'text':'"id"','limit':1}},'edit')
        denied=ep.tool('cy_resources_grep',{'uri':page['resource']['uri'],'text':'"id"','limit':1},error=True)
        assert any(code in json.dumps(denied) for code in ('AccessDenied','ResourceNotFound')),denied
        _,status,_=ep.post({'method':'invoke','name':'documents_list'},'read')
        assert status==200
        request=urllib.request.Request(ep.value['url'],data=b'{"method":"describe"}',headers={'Content-Type':'application/json'})
        try:urllib.request.urlopen(request,timeout=10)
        except urllib.error.HTTPError as error:assert error.code==401
        else:raise AssertionError('Protected accepted address without token')
    return {'passed':True,'checks':['Protected token requirement, read/edit controls and private result ownership']}

def custom_docs(cli,folder):
    config={'codeMode':False,'documentation':{'enabled':True,'entries':[{'id':'custom','title':'Example PDF reference','uri':'https://documentation.invalid/reference.pdf','format':'pdf','kind':'app'}]}}
    with service(cli,folder,config) as (ep,_):
        result=ep.tool('cy_tools_search',{'view':'documentation'});assert result['total_documents']==1 and result['documentation'][0]['format']=='pdf' and not result['documentation'][0]['readable']
    with service(cli,folder.with_name(folder.name+'-off'),{'codeMode':False,'documentation':False}) as (ep,_):
        tools=ep.rpc('tools/list',{})['result']['tools'];search=next(t for t in tools if t['name']=='cy_tools_search');assert 'documentation' not in search['inputSchema']['properties']['view']['enum']
    return {'passed':True,'checks':['custom format metadata without download; explicit documentation disable']}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('cli',type=Path);parser.add_argument('--without-code-mode',action='store_true');parser.add_argument('--report',type=Path,required=True);args=parser.parse_args();cli=args.cli.resolve();report=[]
    try:
        with tempfile.TemporaryDirectory(prefix='reader-sdk080-') as name:
            root=Path(name)
            # Independent profiles also run concurrently; no global ports/data paths.
            jobs=[(exercise,(cli,root/'plain',False)),(profiles,(cli,root/'protected')),(custom_docs,(cli,root/'custom'))]
            if not args.without_code_mode:jobs.append((exercise,(cli,root/'code',True)))
            with ThreadPoolExecutor(max_workers=4) as pool:
                futures=[pool.submit(fn,*values) for fn,values in jobs]
                errors=[]
                for future in futures:
                    try:report.append(future.result())
                    except Exception as error:errors.append(str(error))
                assert not errors,errors
            if args.without_code_mode:
                config=root/'unsupported.json';config.write_text('{"codeMode":true}',encoding='utf-8')
                result=subprocess.run([str(cli),'--data-dir',str(root/'unsupported'),'--config',str(config),'invoke','automation_status'],capture_output=True,encoding='utf-8',timeout=15)
                assert result.returncode!=0 and 'Unsupported' in result.stderr
        args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps({'passed':True,'cases':report},ensure_ascii=False,indent=2),encoding='utf-8');print('SDK 0.8 acceptance passed:',sum(len(item['checks']) for item in report),'checks')
    except BaseException as error:
        args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps({'passed':False,'completed':report,'error':str(error)},ensure_ascii=False,indent=2),encoding='utf-8');raise
if __name__=='__main__':main()
