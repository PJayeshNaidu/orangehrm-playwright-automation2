@echo off
set BASE_URL=https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
echo ========================================================
echo  Launching Playwright Test for OrangeHRM (Headed)...
echo ========================================================
npx playwright test --config=orangehrm_app/playwright.config.ts --project=firefox --headed
pause
