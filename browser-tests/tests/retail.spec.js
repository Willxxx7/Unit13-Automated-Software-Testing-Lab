const {test,expect}=require('@playwright/test');
test('TC-WEB-001 catalogue loads without page errors',async({page})=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const response=await page.goto('/');
 expect(response.status()).toBe(200);
 await expect(page.locator('body')).toBeVisible();
 expect(errors).toEqual([]);
});
test('TC-WEB-002 catalogue API returns products',async({request})=>{
 const response=await request.get('/api/products');
 expect(response.status()).toBe(200);
 expect((await response.json()).length).toBeGreaterThan(0);
});
test('TC-WEB-003 checkout requires authentication',async({request})=>{
 const response=await request.post('/api/checkout');
 expect(response.status()).toBe(401);
 expect(await response.json()).toHaveProperty('error');
});