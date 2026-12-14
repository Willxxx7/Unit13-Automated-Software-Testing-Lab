const {test,expect}=require('@playwright/test');
const AxeBuilder=require('@axe-core/playwright').default;
test('TC-A11Y-001 catalogue accessibility',async({page})=>{
 await page.goto('/');
 const result=await new AxeBuilder({page}).analyze();
 await test.info().attach('axe-results',{body:JSON.stringify(result,null,2),contentType:'application/json'});
 expect(result.violations).toEqual([]);
});
