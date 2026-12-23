#!/usr/bin/env python3
import subprocess as s, sys, os, time, json, pathlib, socket, datetime
P=pathlib.Path(__file__).resolve().parent
rules=json.loads((P/'rules.json').read_text())['rules']
def emit(**d): print(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),**d)),flush=True)
def cmd(*a): return s.check_output(a,text=True).strip()
def server():
 from http.server import BaseHTTPRequestHandler, HTTPServer
 class H(BaseHTTPRequestHandler):
  def do_GET(self):
   self.send_response(200); self.end_headers(); self.wfile.write(b'LAB-OK')
  def log_message(self,*a): pass
 HTTPServer((sys.argv[2],8080),H).serve_forever()
def gateway():
 from http.server import BaseHTTPRequestHandler, HTTPServer
 import urllib.request
 phase=sys.argv[2]
 class H(BaseHTTPRequestHandler):
  def do_GET(self):
   zone={'/business':'business','/cde':'cde'}.get(self.path)
   if not zone: self.send_error(404); return
   allow=zone=='business' or phase=='baseline'
   e=dict(kind='flow',src_zone='vendor',dst_zone=zone,outcome='allow' if allow else 'deny')
   if allow:
    try:
     with urllib.request.urlopen('http://'+{'business':'10.77.20.2','cde':'10.77.30.2'}[zone]+':8080/',timeout=2) as r: body=r.read()
    except Exception: self.send_error(502); return
   else: body=b'DENIED'
   emit(type='gateway_decision',phase=phase,event=e,alerts=[r['id'] for r in rules if all(e.get(k)==v for k,v in r['match'].items())])
   self.send_response(200 if allow else 403); self.end_headers(); self.wfile.write(body)
  def log_message(self,*a): pass
 HTTPServer(('10.77.10.1',8080),H).serve_forever()
def probe():
 import urllib.request,urllib.error
 try:
  with urllib.request.urlopen(sys.argv[2],timeout=2) as r: print(r.status,r.read().decode())
 except urllib.error.HTTPError as e: print(e.code,e.read().decode())
 except OSError: print('UNREACHABLE')
def main():
 # Refuse execution in a namespace containing any pre-existing non-loopback interface.
 assert os.environ.get('TARGET_LAB_ISOLATED')=='yes'
 assert [x.split(': ')[1].split('@')[0] for x in cmd('ip','-o','link','show').splitlines()]==['lo'], 'Not an empty namespace'
 ps=[]; hosts={}
 try:
  cmd('ip','link','set','lo','up')
  for zone,n in [('vendor',10),('business',20),('cde',30)]:
   p=s.Popen(['unshare','-n','sleep','300']); ps.append(p); time.sleep(.15); hosts[zone]=p.pid
   a,b='rt'+str(n),'ep'+str(n)
   cmd('ip','link','add','name',a,'type','veth','peer','name',b)
   cmd('ip','link','set','dev',b,'netns',str(p.pid))
   cmd('ip','addr','add',f'10.77.{n}.1/24','dev',a); cmd('ip','link','set',a,'up')
   def h(*args): return cmd('nsenter','-t',str(p.pid),'-n',*args)
   h('ip','link','set','lo','up'); h('ip','addr','add',f'10.77.{n}.2/24','dev',b); h('ip','link','set',b,'up')
   emit(type='inventory',zone=zone,interfaces=h('ip','-br','addr'),routes=h('ip','route'))
   assert 'default' not in h('ip','route')
   if zone!='vendor': ps.append(s.Popen(['nsenter','-t',str(p.pid),'-n',sys.executable,__file__,'server',f'10.77.{n}.2']))
  emit(type='inventory',zone='gateway',routes=cmd('ip','route')); assert 'default' not in cmd('ip','route')
  time.sleep(.4)
  for phase in ['baseline','hardened']:
   g=s.Popen([sys.executable,__file__,'gateway',phase]); ps.append(g); time.sleep(.4)
   for path,expected in [('business','200 LAB-OK'),('cde','200 LAB-OK' if phase=='baseline' else '403 DENIED')]:
    actual=cmd('nsenter','-t',str(hosts['vendor']),'-n',sys.executable,__file__,'probe','http://10.77.10.1:8080/'+path)
    emit(type='test',phase=phase,target=path,expected=expected,actual=actual,passed=actual==expected); assert actual==expected
   actual=cmd('nsenter','-t',str(hosts['vendor']),'-n',sys.executable,__file__,'probe','http://10.77.30.2:8080/')
   emit(type='test',phase=phase,target='direct CDE',expected='UNREACHABLE',actual=actual,passed=actual=='UNREACHABLE'); assert actual=='UNREACHABLE'
   g.terminate(); g.wait(); time.sleep(.2)
 finally:
  for p in reversed(ps):
   if p.poll() is None: p.terminate()
  for p in ps: p.wait()
if __name__=='__main__':
 {'server':server,'gateway':gateway,'probe':probe}.get(sys.argv[1] if len(sys.argv)>1 else '',main)()
