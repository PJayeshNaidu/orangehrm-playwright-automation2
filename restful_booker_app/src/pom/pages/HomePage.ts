import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class HomePage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["HomePage_ctrl_auto"] = {
      strategies: [
        { type: "text", value: "Thanks for getting in touch" },
        { type: "css", value: "div.card" },
        { type: "css", value: "div.col-lg-8" },
      ],
      component: "none",
    };

    this.fieldStrategies["Name"] = {
      strategies: [
        { type: "data-testid", value: "ContactName" },
        { type: "id", value: "name" },
        { type: "role", value: "Name", role: "textbox" },
        { type: "label", value: "Name" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "root-container" },
        { type: "css", value: "#name" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#name" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Email"] = {
      strategies: [
        { type: "data-testid", value: "ContactEmail" },
        { type: "id", value: "email" },
        { type: "role", value: "Email", role: "textbox" },
        { type: "label", value: "Email" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "root-container" },
        { type: "css", value: "#email" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#email" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Phone"] = {
      strategies: [
        { type: "data-testid", value: "ContactPhone" },
        { type: "id", value: "phone" },
        { type: "role", value: "Phone", role: "textbox" },
        { type: "label", value: "Phone" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]", anchor: "root-container" },
        { type: "css", value: "#phone" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#phone" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Subject"] = {
      strategies: [
        { type: "data-testid", value: "ContactSubject" },
        { type: "id", value: "subject" },
        { type: "role", value: "Subject", role: "textbox" },
        { type: "label", value: "Subject" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]", anchor: "root-container" },
        { type: "css", value: "#subject" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#subject" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["description"] = {
      strategies: [
        { type: "data-testid", value: "ContactDescription" },
        { type: "id", value: "description" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]", anchor: "root-container" },
        { type: "css", value: "#description" },
        { type: "css", value: "textarea.form-control" },
        { type: "css", value: "textarea#description" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Submit"] = {
      strategies: [
        { type: "role", value: "Submit", role: "button" },
        { type: "label", value: "Submit" },
        { type: "exact-text", value: "Submit" },
        { type: "text", value: "Submit" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]", anchor: "root-container" },
        { type: "css", value: "button.btn" },
        { type: "css", value: "div.col-lg-8 > div.card.shadow > div.card-body.p-4 > form > div.d-grid:nth-of-type(6) > button.btn.btn-primary" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Admin panel"] = {
      strategies: [
        { type: "role", value: "Admin panel", role: "link" },
        { type: "label", value: "Admin panel" },
        { type: "exact-text", value: "Admin panel" },
        { type: "text", value: "Admin panel" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/footer[1]/div[1]/div[2]/small[1]/a[4]", anchor: "root-container" },
        { type: "css", value: "div > footer.bg-dark.text-white > div.container > div.text-center:nth-of-type(2) > small > a:nth-of-type(4)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/footer[1]/div[1]/div[2]/small[1]/a[4]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Name"] = {
      strategies: [
        { type: "data-testid", value: "ContactName" },
        { type: "id", value: "name" },
        { type: "role", value: "Name", role: "textbox" },
        { type: "label", value: "Name" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "root-container" },
        { type: "css", value: "#name" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#name" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Email"] = {
      strategies: [
        { type: "data-testid", value: "ContactEmail" },
        { type: "id", value: "email" },
        { type: "role", value: "Email", role: "textbox" },
        { type: "label", value: "Email" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "root-container" },
        { type: "css", value: "#email" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#email" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Phone"] = {
      strategies: [
        { type: "data-testid", value: "ContactPhone" },
        { type: "id", value: "phone" },
        { type: "role", value: "Phone", role: "textbox" },
        { type: "label", value: "Phone" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]", anchor: "root-container" },
        { type: "css", value: "#phone" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#phone" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Subject"] = {
      strategies: [
        { type: "data-testid", value: "ContactSubject" },
        { type: "id", value: "subject" },
        { type: "role", value: "Subject", role: "textbox" },
        { type: "label", value: "Subject" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]", anchor: "root-container" },
        { type: "css", value: "#subject" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input#subject" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[4]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Description"] = {
      strategies: [
        { type: "data-testid", value: "ContactDescription" },
        { type: "id", value: "description" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]", anchor: "root-container" },
        { type: "css", value: "#description" },
        { type: "css", value: "textarea.form-control" },
        { type: "css", value: "textarea#description" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[5]/textarea[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_btn_Submit"] = {
      strategies: [
        { type: "role", value: "Submit", role: "button" },
        { type: "label", value: "Submit" },
        { type: "exact-text", value: "Submit" },
        { type: "text", value: "Submit" },
        { type: "xpath", value: "//*[@id=\"contact\"]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]", anchor: "contact" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]", anchor: "root-container" },
        { type: "css", value: "button.btn" },
        { type: "css", value: "div.col-lg-8 > div.card.shadow > div.card-body.p-4 > form > div.d-grid:nth-of-type(6) > button.btn.btn-primary" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/section[3]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[6]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_lnk_AdminPanel"] = {
      strategies: [
        { type: "role", value: "Admin panel", role: "link" },
        { type: "label", value: "Admin panel" },
        { type: "exact-text", value: "Admin panel" },
        { type: "text", value: "Admin panel" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/footer[1]/div[1]/div[2]/small[1]/a[4]", anchor: "root-container" },
        { type: "css", value: "div > footer.bg-dark.text-white > div.container > div.text-center:nth-of-type(2) > small > a:nth-of-type(4)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/footer[1]/div[1]/div[2]/small[1]/a[4]" },
      ],
      component: "none",
    };
  }
}
