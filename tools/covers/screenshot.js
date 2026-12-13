// Takes the screenshots the covers are made from. Needs Playwright and a Chromium build;
// it serves three.js from a local npm copy because the CDN may be unreachable.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/tmp/chs/chrome-headless-shell/linux-133.0.6943.141/chrome-headless-shell-linux64/chrome-headless-shell',
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 412, height: 915 }, deviceScaleFactor: 4, isMobile: true, hasTouch: true });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.log('pageerror:', e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.171.0/build/*', r => r.fulfill({ status: 200, contentType: 'application/javascript', body: fs.readFileSync('/tmp/three/package/build/' + r.request().url().split('/').pop()) }));
  await p.goto('file:///mnt/project-files/FamilyGames/docs/games/prism-breaker/index.html');
  await p.waitForTimeout(2500);
  await p.screenshot({ path: 'pb1.png' });
  await p.getByText(/START LEVEL/i).first().click();
  await p.waitForTimeout(2500);
  await p.screenshot({ path: 'pb2.png' });
  await p.mouse.move(206, 700); await p.mouse.down(); await p.mouse.move(150, 720, {steps:5}); await p.mouse.up();
  await p.waitForTimeout(1500);
  await p.screenshot({ path: 'pb3.png' });
  const p2 = await ctx.newPage();
  await p2.goto('file:///mnt/project-files/FamilyGames/docs/games/marble-groove/index.html');
  await p2.evaluate(() => localStorage.setItem('marbleGroove.v1', JSON.stringify({tipSeen:true, level:3, cur:3})));
  await p2.reload(); await p2.waitForTimeout(2000);
  await p2.screenshot({ path: 'mg2.png' });
  await b.close();
})();
