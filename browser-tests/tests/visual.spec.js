const {test,expect}=require('@playwright/test');
test('TC-VIS-001 catalogue visual baseline',async({page})=>{
 await page.goto('/');
 await expect(page).toHaveScreenshot('catalogue.png',{animations:'disabled',fullPage:true});
});
