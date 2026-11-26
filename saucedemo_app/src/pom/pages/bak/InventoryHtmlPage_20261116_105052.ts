import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class InventoryHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["InventoryHtmlPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "InventoryHtmlPage_ctrl_auto" },
      ],
      component: "none",
    };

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

    this.fieldStrategies["1"] = {
      strategies: [
        { type: "data-test", value: "shopping-cart-link" },
        { type: "role", value: "Cart, 1 items", role: "button" },
        { type: "aria-label", value: "Cart, 1 items" },
        { type: "label", value: "Cart, 1 items" },
        { type: "exact-text", value: "1" },
        { type: "text", value: "1" },
        { type: "xpath", value: "//*[@id=\"shopping_cart_container\"]/a[1]", anchor: "shopping_cart_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[3]/a[1]", anchor: "header_container" },
        { type: "css", value: "a.shopping_cart_link" },
        { type: "css", value: "div#shopping_cart_container > a.shopping_cart_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/a[1]" },
      ],
      component: "none",
    };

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

    this.fieldStrategies["InventoryHtmlPage_lnk_Cart1Items"] = {
      strategies: [
        { type: "data-test", value: "shopping-cart-link" },
        { type: "role", value: "Cart, 1 items", role: "button" },
        { type: "aria-label", value: "Cart, 1 items" },
        { type: "label", value: "Cart, 1 items" },
        { type: "exact-text", value: "1" },
        { type: "text", value: "1" },
        { type: "xpath", value: "//*[@id=\"shopping_cart_container\"]/a[1]", anchor: "shopping_cart_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[3]/a[1]", anchor: "header_container" },
        { type: "css", value: "a.shopping_cart_link" },
        { type: "css", value: "div#shopping_cart_container > a.shopping_cart_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/a[1]" },
      ],
      component: "none",
    };
  }
}
