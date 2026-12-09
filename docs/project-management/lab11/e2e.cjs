const { chromium } = require(process.env.PW_CORE || 'playwright-core');
(async () => {
  const browser = await chromium.launch({ channel: 'msedge' });
  const page = await browser.newPage();
  const start = Date.now();
  async function test(name, action) {
    try { await action(); console.log('PASSED', name); }
    catch { console.log('FAILED', name); process.exitCode = 1; }
  }
  try {
    await test('Кіру формасы', async () => {
      await page.goto('http://localhost:5174/login');
      await page.locator('form input[type=password]').waitFor({timeout:5000});
    });
    await test('Каталогта тауар бар', async () => {
      await page.goto('http://localhost:5174/products');
      await page.locator('.product-card').first().waitFor({timeout:5000});
    });
    await test('Мобильді тіркелу формасы', async () => {
      await page.setViewportSize({width:390,height:844});
      await page.goto('http://localhost:5174/register');
      await page.locator('.auth-form button[type=submit]').waitFor({timeout:5000});
      if (!await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)) throw Error();
    });
  } finally { await browser.close(); console.log('ms', Date.now()-start); }
})().catch(() => { console.error('Браузерді іске қосу қатесі'); process.exitCode=1; });
