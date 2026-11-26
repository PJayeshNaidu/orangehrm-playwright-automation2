import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class InventoryHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["Add to cart"] = {
      strategies: [
        { type: "data-test", value: "add-to-cart-sauce-labs-backpack" },
        { type: "id", value: "add-to-cart-sauce-labs-backpack" },
        { type: "role", value: "Add to cart", role: "button" },
        { type: "label", value: "Add to cart" },
        { type: "name", value: "add-to-cart-sauce-labs-backpack" },
        { type: "exact-text", value: "Add to cart" },
        { type: "text", value: "Add to cart" },
        { type: "xpath", value: "//*[@id=\"inventory_container\"]/div[1]/div[1]/div[2]/div[2]/button[1]", anchor: "inventory_container" },
        { type: "xpath", value: "//*[@id=\"inventory_container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/button[1]", anchor: "inventory_container" },
        { type: "css", value: "#add-to-cart-sauce-labs-backpack" },
        { type: "css", value: "button.btn.btn_primary.btn_small" },
        { type: "css", value: "button[name=\"add-to-cart-sauce-labs-backpack\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["2"] = {
      strategies: [
        { type: "data-test", value: "shopping-cart-link" },
        { type: "role", value: "Cart, 2 items", role: "button" },
        { type: "aria-label", value: "Cart, 2 items" },
        { type: "label", value: "Cart, 2 items" },
        { type: "exact-text", value: "2" },
        { type: "text", value: "2" },
        { type: "xpath", value: "//*[@id=\"shopping_cart_container\"]/a[1]", anchor: "shopping_cart_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[3]/a[1]", anchor: "header_container" },
        { type: "css", value: "a.shopping_cart_link" },
        { type: "css", value: "div#shopping_cart_container > a.shopping_cart_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["3"] = this.fieldStrategies["2"];
    this.fieldStrategies["4"] = this.fieldStrategies["2"];
    this.fieldStrategies["Cart"] = this.fieldStrategies["2"];
    this.fieldStrategies["shopping_cart_link"] = this.fieldStrategies["2"];

    this.fieldStrategies["InventoryHtmlPage_btn_AddToCart"] = {
      strategies: [
        { type: "data-test", value: "add-to-cart-sauce-labs-backpack" },
        { type: "id", value: "add-to-cart-sauce-labs-backpack" },
        { type: "role", value: "Add to cart", role: "button" },
        { type: "label", value: "Add to cart" },
        { type: "name", value: "add-to-cart-sauce-labs-backpack" },
        { type: "exact-text", value: "Add to cart" },
        { type: "text", value: "Add to cart" },
        { type: "xpath", value: "//*[@id=\"inventory_container\"]/div[1]/div[1]/div[2]/div[2]/button[1]", anchor: "inventory_container" },
        { type: "xpath", value: "//*[@id=\"inventory_container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/button[1]", anchor: "inventory_container" },
        { type: "css", value: "#add-to-cart-sauce-labs-backpack" },
        { type: "css", value: "button.btn.btn_primary.btn_small" },
        { type: "css", value: "button[name=\"add-to-cart-sauce-labs-backpack\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["InventoryHtmlPage_lnk_Cart2Items"] = {
      strategies: [
        { type: "data-test", value: "shopping-cart-link" },
        { type: "role", value: "Cart, 2 items", role: "button" },
        { type: "aria-label", value: "Cart, 2 items" },
        { type: "label", value: "Cart, 2 items" },
        { type: "exact-text", value: "2" },
        { type: "text", value: "2" },
        { type: "xpath", value: "//*[@id=\"shopping_cart_container\"]/a[1]", anchor: "shopping_cart_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[3]/a[1]", anchor: "header_container" },
        { type: "css", value: "a.shopping_cart_link" },
        { type: "css", value: "div#shopping_cart_container > a.shopping_cart_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/a[1]" },
      ],
      component: "none",
    };
    this.fieldStrategies["Remove"] = {
      strategies: [
        { type: "role", value: "Remove", role: "button" },
        { type: "text", value: "Remove" },
        { type: "css", value: "button[data-test^='remove']" },
        { type: "css", value: ".btn_secondary" },
      ],
      component: "none",
    };
  }
}
