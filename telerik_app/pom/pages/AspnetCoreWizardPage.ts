import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class AspnetCoreWizardPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["AspnetCoreWizardPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "AspnetCoreWizardPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Next"] = {
      strategies: [
        { type: "data-role", value: "button" },
        { type: "role", value: "Next", role: "button" },
        { type: "label", value: "Next" },
        { type: "exact-text", value: "Next" },
        { type: "text", value: "Next" },
        { type: "xpath", value: "//*[@id=\"wizard-0\"]/div[2]/span[2]/button[1]", anchor: "wizard-0" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[1]/div[2]/span[2]/button[1]", anchor: "wizard" },
        { type: "css", value: "button.k-button-primary.k-focus" },
        { type: "css", value: "div#wizard-0 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary" },
        { type: "css", value: "div#wizard-1 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[1]/div[2]/span[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Full Name:"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.FullName" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The FullName field is required." },
        { type: "data-bind", value: "value:PersonalDetails.FullName" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Full Name:", role: "textbox" },
        { type: "aria-labelledby", value: "Full Name:" },
        { type: "label", value: "Full Name:" },
        { type: "name", value: "PersonalDetails.FullName" },
        { type: "title", value: "FullName" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.FullName" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.FullName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Country:"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.Country" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The Country field is required." },
        { type: "data-bind", value: "value:PersonalDetails.Country" },
        { type: "data-role", value: "autocomplete" },
        { type: "role", value: "Country:", role: "combobox" },
        { type: "aria-labelledby", value: "Country:" },
        { type: "label", value: "Country:" },
        { type: "name", value: "PersonalDetails.Country" },
        { type: "title", value: "Country" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-expanded", value: "true" },
        { type: "aria-autocomplete", value: "list" },
        { type: "aria-controls", value: "PersonalDetails.Country_listbox" },
        { type: "aria-busy", value: "false" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.Country" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.Country\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Germany"] = {
      strategies: [
        { type: "label", value: "Germany" },
        { type: "exact-text", value: "Germany" },
        { type: "text", value: "Germany" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Country_listbox\"]/li[1]/span[1]", anchor: "PersonalDetails.Country_listbox" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Country-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "PersonalDetails.Country-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#PersonalDetails.Country_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Female"] = {
      strategies: [
        { type: "id", value: "e9465aa6-3b6b-4f07-8321-4ea662c6b3fa" },
        { type: "data-role", value: "radiobutton" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The Gender field is required." },
        { type: "role", value: "Female", role: "radio" },
        { type: "label", value: "Female" },
        { type: "name", value: "PersonalDetails.Gender" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Gender\"]/li[1]/span[1]/input[1]", anchor: "PersonalDetails.Gender" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[3]/div[1]/ul[1]/li[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "css", value: "#e9465aa6-3b6b-4f07-8321-4ea662c6b3fa" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"PersonalDetails.Gender\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[1]/ul[1]/li[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["About:(Optional)"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.About" },
        { type: "data-bind", value: "value:PersonalDetails.About" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "About:(Optional)", role: "textbox" },
        { type: "aria-labelledby", value: "About:(Optional)" },
        { type: "label", value: "About:(Optional)" },
        { type: "name", value: "PersonalDetails.About" },
        { type: "title", value: "About" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.About" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.About\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Card Number:"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CardNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CardNumber field is required." },
        { type: "data-validmasknumber-msg", value: "Card number is incomplete" },
        { type: "data-bind", value: "value:PaymentDetails.CardNumber" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "Card Number:", role: "textbox" },
        { type: "aria-labelledby", value: "Card Number:" },
        { type: "label", value: "Card Number:" },
        { type: "name", value: "PaymentDetails.CardNumber" },
        { type: "title", value: "CardNumber" },
        { type: "aria-placeholder", value: "0000-0000-0000-0000" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CardNumber" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CardNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CSV Number:"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CSVNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CSVNumber field is required." },
        { type: "data-validmaskcsv-msg", value: "CSV code is incomplete" },
        { type: "data-bind", value: "value:PaymentDetails.CSVNumber" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "CSV Number:", role: "textbox" },
        { type: "aria-labelledby", value: "CSV Number:" },
        { type: "label", value: "CSV Number:" },
        { type: "name", value: "PaymentDetails.CSVNumber" },
        { type: "title", value: "CSVNumber" },
        { type: "aria-placeholder", value: "000" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CSVNumber" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CSVNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Expiration Date:"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.ExpirationDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The ExpirationDate field is required." },
        { type: "data-bind", value: "value:PaymentDetails.ExpirationDate" },
        { type: "data-role", value: "dateinput" },
        { type: "role", value: "Expiration Date:", role: "textbox" },
        { type: "aria-labelledby", value: "Expiration Date:" },
        { type: "label", value: "Expiration Date:" },
        { type: "name", value: "PaymentDetails.ExpirationDate" },
        { type: "title", value: "ExpirationDate" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.ExpirationDate" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.ExpirationDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Card Holder Name:"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CardHolderName" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CardHolderName field is required." },
        { type: "data-bind", value: "value:PaymentDetails.CardHolderName" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Card Holder Name:", role: "textbox" },
        { type: "aria-labelledby", value: "Card Holder Name:" },
        { type: "label", value: "Card Holder Name:" },
        { type: "name", value: "PaymentDetails.CardHolderName" },
        { type: "title", value: "CardHolderName" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CardHolderName" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CardHolderName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Done"] = {
      strategies: [
        { type: "data-role", value: "button" },
        { type: "role", value: "Done", role: "button" },
        { type: "label", value: "Done" },
        { type: "exact-text", value: "Done" },
        { type: "text", value: "Done" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[2]/span[2]/button[2]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[2]/span[2]/button[2]", anchor: "wizard" },
        { type: "css", value: "button.k-button-primary.k-focus" },
        { type: "css", value: "div#wizard-2 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[2]/span[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["PaymentDetails.PaymentType"] = {
      strategies: [
        { type: "id", value: "visa" },
        { type: "name", value: "PaymentDetails.PaymentType" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#visa" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"PaymentDetails.PaymentType\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["OK"] = {
      strategies: [
        { type: "role", value: "OK", role: "button" },
        { type: "label", value: "OK" },
        { type: "exact-text", value: "OK" },
        { type: "text", value: "OK" },
        { type: "css", value: "html.k-meridian-main.kd-mode > body > div.k-dialog-wrapper:nth-of-type(15) > div.k-window.k-dialog:nth-of-type(2) > div.k-dialog-actions.k-actions:nth-of-type(3) > button.k-button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[2]/div[3]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_btn_Next"] = {
      strategies: [
        { type: "data-role", value: "button" },
        { type: "role", value: "Next", role: "button" },
        { type: "label", value: "Next" },
        { type: "exact-text", value: "Next" },
        { type: "text", value: "Next" },
        { type: "xpath", value: "//*[@id=\"wizard-0\"]/div[2]/span[2]/button[1]", anchor: "wizard-0" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[1]/div[2]/span[2]/button[1]", anchor: "wizard" },
        { type: "css", value: "button.k-button-primary.k-focus" },
        { type: "css", value: "div#wizard-0 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary" },
        { type: "css", value: "div#wizard-1 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[1]/div[2]/span[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PersonaldetailsFullname"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.FullName" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The FullName field is required." },
        { type: "data-bind", value: "value:PersonalDetails.FullName" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Full Name:", role: "textbox" },
        { type: "aria-labelledby", value: "Full Name:" },
        { type: "label", value: "Full Name:" },
        { type: "name", value: "PersonalDetails.FullName" },
        { type: "title", value: "FullName" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.FullName" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.FullName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PersonaldetailsCountry"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.Country" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The Country field is required." },
        { type: "data-bind", value: "value:PersonalDetails.Country" },
        { type: "data-role", value: "autocomplete" },
        { type: "role", value: "Country:", role: "combobox" },
        { type: "aria-labelledby", value: "Country:" },
        { type: "label", value: "Country:" },
        { type: "name", value: "PersonalDetails.Country" },
        { type: "title", value: "Country" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-expanded", value: "true" },
        { type: "aria-autocomplete", value: "list" },
        { type: "aria-controls", value: "PersonalDetails.Country_listbox" },
        { type: "aria-busy", value: "false" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.Country" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.Country\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["AspnetCoreWizardPage_opt_PersonaldetailsCountOption"] = {
      strategies: [
        { type: "label", value: "Germany" },
        { type: "exact-text", value: "Germany" },
        { type: "text", value: "Germany" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Country_listbox\"]/li[1]/span[1]", anchor: "PersonalDetails.Country_listbox" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Country-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "PersonalDetails.Country-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#PersonalDetails.Country_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_rdo_Gender"] = {
      strategies: [
        { type: "id", value: "e9465aa6-3b6b-4f07-8321-4ea662c6b3fa" },
        { type: "data-role", value: "radiobutton" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The Gender field is required." },
        { type: "role", value: "Female", role: "radio" },
        { type: "label", value: "Female" },
        { type: "name", value: "PersonalDetails.Gender" },
        { type: "xpath", value: "//*[@id=\"PersonalDetails.Gender\"]/li[1]/span[1]/input[1]", anchor: "PersonalDetails.Gender" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[3]/div[1]/ul[1]/li[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "css", value: "#e9465aa6-3b6b-4f07-8321-4ea662c6b3fa" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"PersonalDetails.Gender\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[1]/ul[1]/li[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PersonaldetailsAbout"] = {
      strategies: [
        { type: "id", value: "PersonalDetails.About" },
        { type: "data-bind", value: "value:PersonalDetails.About" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "About:(Optional)", role: "textbox" },
        { type: "aria-labelledby", value: "About:(Optional)" },
        { type: "label", value: "About:(Optional)" },
        { type: "name", value: "PersonalDetails.About" },
        { type: "title", value: "About" },
        { type: "xpath", value: "//*[@id=\"wizard-1\"]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard-1" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[2]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PersonalDetails\\.About" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PersonalDetails.About\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[2]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PaymentdetailsCardnumber"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CardNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CardNumber field is required." },
        { type: "data-validmasknumber-msg", value: "Card number is incomplete" },
        { type: "data-bind", value: "value:PaymentDetails.CardNumber" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "Card Number:", role: "textbox" },
        { type: "aria-labelledby", value: "Card Number:" },
        { type: "label", value: "Card Number:" },
        { type: "name", value: "PaymentDetails.CardNumber" },
        { type: "title", value: "CardNumber" },
        { type: "aria-placeholder", value: "0000-0000-0000-0000" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CardNumber" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CardNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CSVNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CSVNumber field is required." },
        { type: "data-validmaskcsv-msg", value: "CSV code is incomplete" },
        { type: "data-bind", value: "value:PaymentDetails.CSVNumber" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "CSV Number:", role: "textbox" },
        { type: "aria-labelledby", value: "CSV Number:" },
        { type: "label", value: "CSV Number:" },
        { type: "name", value: "PaymentDetails.CSVNumber" },
        { type: "title", value: "CSVNumber" },
        { type: "aria-placeholder", value: "000" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CSVNumber" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CSVNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[3]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.ExpirationDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The ExpirationDate field is required." },
        { type: "data-bind", value: "value:PaymentDetails.ExpirationDate" },
        { type: "data-role", value: "dateinput" },
        { type: "role", value: "Expiration Date:", role: "textbox" },
        { type: "aria-labelledby", value: "Expiration Date:" },
        { type: "label", value: "Expiration Date:" },
        { type: "name", value: "PaymentDetails.ExpirationDate" },
        { type: "title", value: "ExpirationDate" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.ExpirationDate" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.ExpirationDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[4]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_txt_PaymentdetailsCardholdername"] = {
      strategies: [
        { type: "id", value: "PaymentDetails.CardHolderName" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "The CardHolderName field is required." },
        { type: "data-bind", value: "value:PaymentDetails.CardHolderName" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Card Holder Name:", role: "textbox" },
        { type: "aria-labelledby", value: "Card Holder Name:" },
        { type: "label", value: "Card Holder Name:" },
        { type: "name", value: "PaymentDetails.CardHolderName" },
        { type: "title", value: "CardHolderName" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#PaymentDetails\\.CardHolderName" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "input[name=\"PaymentDetails.CardHolderName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[5]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_btn_Done"] = {
      strategies: [
        { type: "data-role", value: "button" },
        { type: "role", value: "Done", role: "button" },
        { type: "label", value: "Done" },
        { type: "exact-text", value: "Done" },
        { type: "text", value: "Done" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[2]/span[2]/button[2]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[2]/span[2]/button[2]", anchor: "wizard" },
        { type: "css", value: "button.k-button-primary.k-focus" },
        { type: "css", value: "div#wizard-2 > div.k-wizard-buttons:nth-of-type(2) > span.k-wizard-buttons-right:nth-of-type(2) > button.k-button.k-button-primary:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[2]/span[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype"] = {
      strategies: [
        { type: "id", value: "visa" },
        { type: "name", value: "PaymentDetails.PaymentType" },
        { type: "xpath", value: "//*[@id=\"wizard-2\"]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]", anchor: "wizard-2" },
        { type: "xpath", value: "//*[@id=\"wizard\"]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]", anchor: "wizard" },
        { type: "css", value: "#visa" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"PaymentDetails.PaymentType\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[4]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AspnetCoreWizardPage_btn_Ok"] = {
      strategies: [
        { type: "role", value: "OK", role: "button" },
        { type: "label", value: "OK" },
        { type: "exact-text", value: "OK" },
        { type: "text", value: "OK" },
        { type: "css", value: "html.k-meridian-main.kd-mode > body > div.k-dialog-wrapper:nth-of-type(15) > div.k-window.k-dialog:nth-of-type(2) > div.k-dialog-actions.k-actions:nth-of-type(3) > button.k-button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[2]/div[3]/button[1]" },
      ],
      component: "none",
    };
  }
}
