from playwright.sync_api import sync_playwright
src='file://' + __import__('os').path.abspath(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'lumen_v0.9.7_source.html') + ''
views=[('phone',412,915),('ipad_land',1180,820),('laptop',1920,1080),('phone_land',844,390)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,h in views:
        pg=b.new_context(viewport={'width':w,'height':h}).new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(src);pg.wait_for_timeout(2200)
        pg.screenshot(path=f'/tmp/t_{name}_home.png')
        pg.evaluate("Screens.show('levels')");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/t_{name}_levels.png')
        pg.evaluate("Screens.hide();Bus.emit('play',60)");pg.wait_for_timeout(3500);pg.screenshot(path=f'/tmp/t_{name}_game.png')
        print(name,'page errors:',errs)
    b.close()
