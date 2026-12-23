# Builds the installable web app (GitHub Pages) from the main course file.
import re,hashlib
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open(sys.argv[1] if len(sys.argv)>1 else '../learn-english/index.html').read()
head='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#1f3fff">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Learn English">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'''
assert src.count('<title>Learn English</title>')==1
src=src.replace('<title>Learn English</title>','<title>Learn English</title>\n'+head)
src=src.replace('<footer>A haladásod ebben a böngészőben mentődik.</footer>','<footer>A haladásod ezen az eszközön mentődik. Telepítsd a kezdőképernyőre, és appként használhatod, internet nélkül is.</footer>')
src=src.replace('</body>','''<script>if('serviceWorker' in navigator)addEventListener('load',()=>{const had=!!navigator.serviceWorker.controller;navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>r.update()).catch(()=>{});let done=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had&&!done){done=true;location.reload()}})});</script>
</body>''')
open('index.html','w').write(src)
v=hashlib.sha1(src.encode()).hexdigest()[:10]
sw=open('sw.template.js').read().replace('__V__',v)
open('sw.js','w').write(sw)
print('built',v)
