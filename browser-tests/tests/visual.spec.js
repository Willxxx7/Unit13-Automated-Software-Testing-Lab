const {test,expect}=require('@playwright/test');
test('TC-VIS-001 catalogue visual baseline',async({page})=>{
 test.skip(process.env.VISUAL_TESTS !== '1', 'Requires reviewed platform-specific baseline');
 await page.goto('/');
 await expect(page).toHaveScreenshot('catalogue.png',{animations:'disabled',fullPage:true});
});
