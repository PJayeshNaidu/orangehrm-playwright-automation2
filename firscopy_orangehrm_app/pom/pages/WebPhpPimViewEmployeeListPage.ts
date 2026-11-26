import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class WebPhpPimViewEmployeeListPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["WebPhpPimViewEmployeeListPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "WebPhpPimViewEmployeeListPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Add"] = {
      strategies: [
        { type: "role", value: "Add", role: "button" },
        { type: "label", value: "Add" },
        { type: "exact-text", value: "Add" },
        { type: "text", value: "Add" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/button[1]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary" },
        { type: "css", value: "div.oxd-layout-container:nth-of-type(2) > div.oxd-layout-context:nth-of-type(2) > div.orangehrm-background-container > div.orangehrm-paper-container:nth-of-type(2) > div.orangehrm-header-container:nth-of-type(1) > button.oxd-button.oxd-button--medium" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Type for hints..."] = {
      strategies: [
        { type: "role", value: "Type for hints...", role: "textbox" },
        { type: "label", value: "Type for hints..." },
        { type: "placeholder", value: "Type for hints..." },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]", anchor: "app" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters:nth-of-type(1) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > div.oxd-autocomplete-wrapper > div.oxd-autocomplete-text-input.oxd-autocomplete-text-input--focus:nth-of-type(1) > input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Rechercher"] = {
      strategies: [
        { type: "role", value: "Rechercher", role: "button" },
        { type: "label", value: "Rechercher" },
        { type: "exact-text", value: "Rechercher" },
        { type: "text", value: "Rechercher" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[2]/button[2]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space" },
        { type: "css", value: "div.orangehrm-background-container > div.oxd-table-filter:nth-of-type(1) > div.oxd-table-filter-area:nth-of-type(2) > form.oxd-form > div.oxd-form-actions:nth-of-type(2) > button.oxd-button.oxd-button--medium:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["D\u00e9connexion"] = {
      strategies: [
        { type: "role", value: "D\u00e9connexion", role: "menuitem" },
        { type: "label", value: "D\u00e9connexion" },
        { type: "exact-text", value: "D\u00e9connexion" },
        { type: "text", value: "D\u00e9connexion" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-userdropdown-link" },
        { type: "css", value: "div.oxd-topbar-header-userarea:nth-of-type(3) > ul > li.--active.oxd-userdropdown > ul.oxd-dropdown-menu > li:nth-of-type(4) > a.oxd-userdropdown-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewEmployeeListPage_btn_Add"] = {
      strategies: [
        { type: "role", value: "Add", role: "button" },
        { type: "label", value: "Add" },
        { type: "exact-text", value: "Add" },
        { type: "text", value: "Add" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/button[1]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary" },
        { type: "css", value: "div.oxd-layout-container:nth-of-type(2) > div.oxd-layout-context:nth-of-type(2) > div.orangehrm-background-container > div.orangehrm-paper-container:nth-of-type(2) > div.orangehrm-header-container:nth-of-type(1) > button.oxd-button.oxd-button--medium" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewEmployeeListPage_txt_TypeForHints"] = {
      strategies: [
        { type: "role", value: "Type for hints...", role: "textbox" },
        { type: "label", value: "Type for hints..." },
        { type: "placeholder", value: "Type for hints..." },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]", anchor: "app" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters:nth-of-type(1) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > div.oxd-autocomplete-wrapper > div.oxd-autocomplete-text-input.oxd-autocomplete-text-input--focus:nth-of-type(1) > input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewEmployeeListPage_btn_Rechercher"] = {
      strategies: [
        { type: "role", value: "Rechercher", role: "button" },
        { type: "label", value: "Rechercher" },
        { type: "exact-text", value: "Rechercher" },
        { type: "text", value: "Rechercher" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[2]/button[2]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space" },
        { type: "css", value: "div.orangehrm-background-container > div.oxd-table-filter:nth-of-type(1) > div.oxd-table-filter-area:nth-of-type(2) > form.oxd-form > div.oxd-form-actions:nth-of-type(2) > button.oxd-button.oxd-button--medium:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewEmployeeListPage_mnu_Dconnexion"] = {
      strategies: [
        { type: "role", value: "D\u00e9connexion", role: "menuitem" },
        { type: "label", value: "D\u00e9connexion" },
        { type: "exact-text", value: "D\u00e9connexion" },
        { type: "text", value: "D\u00e9connexion" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-userdropdown-link" },
        { type: "css", value: "div.oxd-topbar-header-userarea:nth-of-type(3) > ul > li.--active.oxd-userdropdown > ul.oxd-dropdown-menu > li:nth-of-type(4) > a.oxd-userdropdown-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]" },
      ],
      component: "none",
    };
  }
}
