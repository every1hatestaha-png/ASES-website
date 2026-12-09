from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess, time, socket
ROOT=Path(__file__).resolve().parents[1]
server=subprocess.Popen(['python','-m','http.server','8766','--bind','127.0.0.1','--directory',str(ROOT/'dist')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for i in range(50):
  try:
   with socket.create_connection(('127.0.0.1',8766),.2):break
  except OSError:time.sleep(.1)
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  page=browser.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
  base='http://127.0.0.1:8766'; paths=['/','/services/','/products/','/facilities/','/about/','/contact/']; widths=[320,360,390,430,768,1024,1280,1440,1920,2560]; issues=[]
  for width in widths:
   page.set_viewport_size({'width':width,'height':900})
   for path in paths:
    response=page.goto(base+path); assert response.status==200
    assert page.locator('h1').count()==1
    overflow=page.evaluate('document.documentElement.scrollWidth > innerWidth')
    if overflow:issues.append((width,path,page.evaluate('document.documentElement.scrollWidth')))
  print('Responsive checks:',len(paths)*len(widths),'overflow issues:',issues)
  page.set_viewport_size({'width':390,'height':844});page.goto(base+'/');page.locator('.menu').click();assert page.locator('#navigation').is_visible();page.keyboard.press('Escape');assert not page.locator('#navigation').is_visible();assert page.locator('.menu').evaluate('(e)=>e===document.activeElement')
  page.screenshot(path=str(ROOT/'mobile-preview.png'),full_page=True)
  page.set_viewport_size({'width':1440,'height':900});page.goto(base+'/');page.screenshot(path=str(ROOT/'desktop-preview.png'),full_page=True)
  page.goto(base+'/contact/?capability=Fabrication'); assert page.locator('#capability').input_value()=='Fabrication'
  assert not page.locator('#rfq').evaluate('(e)=>e.checkValidity()')
  for k,v in {'name':'Test Contact','company':'Test Company','email':'example@example.com','phone':'12345','requirements':'Sample inquiry'}.items():page.locator('#'+k).fill(v)
  page.locator('#rfq button').click(); assert page.locator('#rfq-result').inner_text().startswith('Your inquiry is prepared, not sent.')
  assert 'Sample%20inquiry' in page.locator('#rfq-result a').get_attribute('href')
  page.locator('#requirements').fill('Changed');assert page.locator('#rfq-result').inner_text()==''
  page.emulate_media(reduced_motion='reduce'); assert page.locator('.primary').first.evaluate('(e)=>getComputedStyle(e).transitionDuration')=='0s'
  print('Mobile navigation, Escape focus, form validity, WhatsApp message preparation and reduced motion passed.'); print('JavaScript errors:',errors)
  assert not issues and not errors
  browser.close()
finally: server.terminate();server.wait()
