@echo off
set BASE_URL=https://demos.telerik.com/aspnet-core/wizard
echo ========================================================
echo  Launching Cucumber BDD Test (Headed Browser)...
echo ========================================================
npx cucumber-js telerik_app/features/tstc_enriched_WizardDemo.feature --require-module ts-node/register --require telerik_app/src/steps/support/world.ts --require telerik_app/src/steps/support/hooks.ts --require telerik_app/src/steps/**/*.ts
pause
