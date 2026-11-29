from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent.parent
screens=p/'tests'/'screenshots'
screens.mkdir(exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1000},accept_downloads=True)
    errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
    page.set_content((p/'index.html').read_text())
    assert page.get_by_text('18',exact=True).count()>=1
    page.wait_for_timeout(3100);page.screenshot(path=str(screens/'preview.png'),full_page=True)
    print('PASS overview renders')
    assert page.locator('.flow-node b').all_inner_texts()[0]=='18'
    page.get_by_role('button',name='Replay archive flow illustration').click();assert page.locator('#flowVisual').evaluate("el=>el.classList.contains('playing')")
    page.emulate_media(reduced_motion='reduce');assert page.locator('.flow-dot').evaluate("el=>getComputedStyle(el).animationName")=='none';page.emulate_media(reduced_motion='no-preference');print('PASS live counts, replay and reduced motion')
    def nav(name):page.get_by_role('navigation').get_by_role('button',name=name).click()
    nav('Document library');page.locator('#search').fill('H-003');assert page.locator('tbody tr').count()==1
    page.get_by_role('button',name='Nova inspection scan').click();page.get_by_role('button',name='Save & approve').click();assert 'Resolve all' in page.locator('#toast').inner_text()
    page.locator('#editOwner').select_option('Operations');page.locator('#verifiedScan').check();page.get_by_role('button',name='Save & approve').click();assert page.locator('#drawer').get_by_text('Approved',exact=True).count()==1;page.keyboard.press('Escape');print('PASS search and scan approval guard');nav('Overview');assert page.locator('.flow-node b').all_inner_texts()==['18','9','9'];nav('Document library');print('PASS live counts update after approval')
    page.locator('#search').fill('');page.locator('#asset').select_option('Dvalin');assert page.locator('tbody tr').count()==3
    with page.expect_download() as d:page.get_by_role('button',name='Export metadata CSV').click()
    assert 'HarbourIQ_metadata.csv'==d.value.suggested_filename;print('PASS asset filter and CSV export')
    nav('Digitise & classify');page.get_by_role('button',name='Load sample transcription').click();page.get_by_role('button',name='Analyse document').click();assert page.locator('.process-step').count()==4;assert '3 of 3' in page.locator('.processing').inner_text();page.wait_for_timeout(1000);page.locator('#toast').evaluate('(el)=>el.textContent=""');page.screenshot(path=str(screens/'intake.png'),full_page=True);assert page.locator('#stageType').input_value()=='Operations';assert page.locator('#stageAsset').input_value()=='Nova';page.locator('#stageRetain').fill('2036-11-27');page.get_by_role('button',name='Add to review queue').click();assert 'H-019' in page.locator('#drawer').inner_text();page.locator('#verifiedScan').check();page.get_by_role('button',name='Save & approve').click();assert page.locator('#drawer').get_by_text('Approved',exact=True).count()==1;page.keyboard.press('Escape');print('PASS sample intake and approval')
    nav('Retention');page.get_by_role('button',name='Legacy access register').click();assert page.get_by_role('button',name='Simulate disposition').is_disabled();page.keyboard.press('Escape');page.get_by_role('button',name='Legacy purchase reconciliation').click();page.get_by_role('button',name='Save & approve').click();assert page.get_by_role('button',name='Simulate disposition').is_enabled();page.once('dialog',lambda d:d.accept());page.get_by_role('button',name='Simulate disposition').click();assert 'Simulated disposition complete' in page.locator('#drawer').inner_text();page.keyboard.press('Escape');print('PASS hold guard and confirmed disposition')
    nav('Knowledge assistant');page.get_by_role('button',name='Dvalin maintenance handover',exact=True).click();assert 'H-002' in page.locator('#chat').inner_text();page.locator('#question').fill('unicorn quantum');page.get_by_role('button',name='Ask',exact=True).click();assert 'No supporting accessible record found' in page.locator('#chat').inner_text();print('PASS evidence retrieval and abstention')
    nav('Activity & sources');assert 'Disposed (simulated)' in page.locator('main').inner_text();print('PASS session audit (persistent storage not tested)')
    page.once('dialog',lambda d:d.accept());page.get_by_role('button',name='Reset demo data').click();assert page.get_by_text('18',exact=True).count()>=1;print('PASS reset')
    page.set_viewport_size({'width':390,'height':844});page.locator('#toast').evaluate('(el)=>el.textContent=""');page.wait_for_timeout(3100);page.screenshot(path=str(screens/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');nav('Document library');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');print('PASS mobile layout, library scroll')
    assert not errs,errs;print('PASS no browser errors');browser.close()
