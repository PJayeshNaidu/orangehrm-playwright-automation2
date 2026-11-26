// Auto-generated TypeScript atomic step definitions
// Source: Gherkin feature + workflow fallback + POM Pages registry (Option A)
import { Given, When, Then } from "@cucumber/cucumber";
import { Pages } from "../pom/pages";



// Scenario: As a EndUser I want to transfer funds so that Funds are successfully transferred to the recipient … having permissions EndUser

When("I click \"ctrl_Login\" on \"LoginPage\"", async function() {
  await Pages["LoginPage"].click("ctrl_Login");
});

When("I click \"lnk_Transfer\" on \"DashboardPage\"", async function() {
  await Pages["DashboardPage"].click("lnk_Transfer");
});

When("I fill \"{string}\" into \"txt_ReceiverId\" on \"TransferPage\"", async function(data) {
  await Pages["TransferPage"].fill("txt_ReceiverId", data);
});

When("I fill \"{string}\" into \"txt_Amount\" on \"TransferPage\"", async function(data) {
  await Pages["TransferPage"].fill("txt_Amount", data);
});

When("I click \"lnk_Transfer\" on \"TransferPage\"", async function() {
  await Pages["TransferPage"].click("lnk_Transfer");
});

Then("I expect_visible \"lnk_Transactions\" on \"TransactionsPage\"", async function() {
  await Pages["TransactionsPage"].expect_visible("lnk_Transactions");
});

When("I click \"ctrl_Logout\" on \"TransactionsPage\"", async function() {
  await Pages["TransactionsPage"].click("ctrl_Logout");
});


// Scenario: As a EndUser I want to attempt to transfer funds with invalid input so that User receives an error message for invalid input … having permissions EndUser
