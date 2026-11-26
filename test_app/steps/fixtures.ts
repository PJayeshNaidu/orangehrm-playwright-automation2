import { test as base } from '../reusable_components/fixtures';
import { HomePage } from '../pages/HomePage';
import { PatientSearchPage } from '../pages/PatientSearchPage';
import { PatientRegisterBasicInfoPage } from '../pages/PatientRegisterBasicInfoPage';
import { BasePage } from '../pages/BasePage';

type ComponentsMap = {
  button: any;
  input: any;
  dropdown: any;
  card: any;
  table: any;
};

type PagesRegistry = Record<string, BasePage>;

type PomFixtures = {
  homePage: HomePage;
  patientSearchPage: PatientSearchPage;
  patientRegisterBasicInfoPage: PatientRegisterBasicInfoPage;
  pages: PagesRegistry;
  components: ComponentsMap;
};

export const test = base.extend<PomFixtures>({
  homePage: async ({ page }, use) => {
    await use(new HomePage(page));
  },
  patientSearchPage: async ({ page }, use) => {
    await use(new PatientSearchPage(page));
  },
  patientRegisterBasicInfoPage: async ({ page }, use) => {
    await use(new PatientRegisterBasicInfoPage(page));
  },
  pages: async ({ homePage, patientSearchPage, patientRegisterBasicInfoPage }, use) => {
    await use({
      home: homePage,
      HomePage: homePage,
      PatientSearchPage: patientSearchPage,
      PatientRegisterBasicInfoPage: patientRegisterBasicInfoPage,
    });
  },
  components: async ({ button, input, dropdown, card, table }, use) => {
    await use({
      button,
      input,
      dropdown,
      card,
      table,
    });
  },
});