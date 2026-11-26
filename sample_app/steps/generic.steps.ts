import { When, Then, Given } from "@cucumber/cucumber";
import { Pages } from "../pom/pages";

Given("I navigate on {string}", async function(pageName: string) {
  await Pages[pageName].navigate();
});

When("I click {string} on {string}", async function(control: string, pageName: string) {
  await Pages[pageName].click(control);
});

When("I fill {string} into {string} on {string}", async function(value: string, control: string, pageName: string) {
  await Pages[pageName].fill(control, value);
});

Then("I expect_visible on {string}", async function(pageName: string) {
  await Pages[pageName].expect_visible();
});

Then("I expect_visible {string} on {string}", async function(control: string, pageName: string) {
  await Pages[pageName].expect_visible(control);
});