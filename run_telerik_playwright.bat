@echo off
set BASE_URL=https://demos.telerik.com/aspnet-core/wizard
echo ========================================================
echo  Launching Playwright Test (Headed Browser)...
echo ========================================================
npx playwright test --config=telerik_app/playwright.config.ts --project=firefox --headed
pause
