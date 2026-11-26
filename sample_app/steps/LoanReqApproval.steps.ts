// Auto-generated TypeScript atomic step definitions
// Source: Gherkin feature + workflow fallback + POM Pages registry (Option A)
import { Given, When, Then } from "@cucumber/cucumber";
import { Pages } from "../pom/pages";



// Scenario: As a EndUser I want to submits a loan request so that initiate the loan approval process … having permissions EndUser permissions

When("I click \"ctrl_Login\" on \"LoginPage\"", async function() {
  await Pages["LoginPage"].click("ctrl_Login");
});

When("I fill \"{string}\" into \"txt_Amount\" on \"LoanApplicationPage\"", async function(amount_case1) {
  await Pages["LoanApplicationPage"].fill("txt_Amount", amount_case1);
});

When("I click \"ctrl_ApplyForLoan\" on \"LoanApplicationPage\"", async function() {
  await Pages["LoanApplicationPage"].click("ctrl_ApplyForLoan");
});


// Scenario: As a Approver I want to reviews and approves a loan request so that finalize the loan approval … having permissions Approver permissions

Then("I expect_visible \"ctrl_Approve\" on \"StaffDashboardPage\"", async function() {
  await Pages["StaffDashboardPage"].expect_visible("ctrl_Approve");
});

When("I click \"ctrl_Approve\" on \"StaffDashboardPage\"", async function() {
  await Pages["StaffDashboardPage"].click("ctrl_Approve");
});


// Scenario: As a Admin I want to manages user roles and permissions so that ensure proper access control … having permissions Admin permissions
