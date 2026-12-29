# Build the site copy of a page from its artifact copy: swap the Claude search line for the web app tags, and register the service worker.
import re,sys
pg,title,desc=sys.argv[1],sys.argv[2],sys.argv[3]
s=open(pg+'/index.html',encoding='utf-8').read()
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m and len(m.group(0))<640
t=s.replace(m.group(0),'''<meta name="description" content="%s">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="%s">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121212" media="(prefers-color-scheme: dark)">'''%(desc,title))
i=t.rindex('})();'); t=t[:i]+"if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))navigator.serviceWorker.register('sw.js').catch(()=>{});\n"+t[i:]
open('actual/'+pg+'/index.html','w',encoding='utf-8').write(t); print('site copy of',pg,len(t.encode()))
