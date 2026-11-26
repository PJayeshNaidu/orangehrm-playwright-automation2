# Scenario: User navigates to the Telerik Wizard demo, fills account details, proceeds through personal information and user preferences, and completes the registration wizard confirmation.

## Overview

This scenario describes a user completing the Telerik ASP.NET Core Wizard demo located at `/aspnet-core/wizard`. The user progresses through multiple steps, entering personal details and payment information, and then submits the wizard form to complete registration.

The scope covers the visible user actions on the wizard page: navigation through steps using the wizard controls, data entry into form fields, selection of radio options, final submission via the "Done" button, and acknowledgement via an "OK" confirmation button.

---

## High-level Steps

1. User is on the Telerik Wizard demo page: `/aspnet-core/wizard`.
2. User advances from the initial wizard step by clicking **Next**.
3. User enters personal details:
   - Full name
   - Country (with selection from a list)
   - Gender (radio group)
   - About text
4. User clicks **Next** to proceed to the payment/user preferences step.
5. User enters payment details:
   - Payment type (radio group)
   - Card number
   - CSV number
   - Expiration date
   - Card holder name
6. User completes the wizard by clicking **Done**, submitting the wizard form.
7. User acknowledges the completion/confirmation by clicking **OK**.

---

## Key Details / Notes

- **Page context**
  - All actions occur on the `/aspnet-core/wizard` page.
  - The wizard is implemented as a multi-step form (referred to as `form: wizard` in the context).

- **Navigation**
  - Step transitions are driven by wizard buttons:
    - **Next**: moves forward between steps.
    - **Done**: submits the wizard at the final step.
  - No backward navigation is recorded in this scenario.

- **Personal details step**
  - Fields entered:
    - `PersonalDetails.FullName`: `"aron"`
    - `PersonalDetails.Country`: `"ger"` followed by explicit selection of `"Germany"` from a list (span click).
    - Gender: `"Female"` selected from a radio group.
    - `PersonalDetails.About`: `"test"`.
  - Country selection involves both text entry and a discrete item selection.

- **Payment / preferences step**
  - Payment type selected:
    - `PaymentDetails.PaymentType`: `"Visa"` (radio group).
  - Card details entered:
    - `PaymentDetails.CardNumber`: `"1234-5678-9098-7654"`
    - `PaymentDetails.CSVNumber`: `"234"`
    - `PaymentDetails.ExpirationDate`: `"month/2222"`
    - `PaymentDetails.CardHolderName`: `"aron micheal"`.

- **Submission and confirmation**
  - The wizard form is submitted via the **Done** button:
    - Action: `Form submit via "Done" (form: wizard)`.
  - After submission, the user clicks an **OK** button, indicating a confirmation or completion dialog.
  - No error dialogs or validation failures are recorded in this scenario.

- **Data and behavior constraints (from context only)**
  - The scenario shows successful progression through all steps with the provided values.
  - The context does not specify validation rules, error handling, or backend API calls beyond the form submission event.

---

## Relevant Excerpts

> Page: `/aspnet-core/wizard`

> Click "Next" button

> Enter `PersonalDetails.FullName`: `"aron"`

> Enter `PersonalDetails.Country`: `"ger"`  
> Click `"Germany"` span

> Choose `"Female"` in Gender: radio group

> Enter `PersonalDetails.About`: `"test"`

> Click `"Next"` button

> Choose `"Visa"` in `PaymentDetails.PaymentType` radio group

> Enter `PaymentDetails.CardNumber`: `"1234-5678-9098-7654"`

> Enter `PaymentDetails.CSVNumber`: `"234"`

> Enter `PaymentDetails.ExpirationDate`: `"month/2222"`

> Enter `PaymentDetails.CardHolderName`: `"aron micheal"`

> Click `"Done"` button  
> Form submit via `"Done"` (form: wizard)

> Click `"OK"` button

---

## See Also

- **App Flow – WizardDemo**  
  `../app_flows/app_flow_WizardDemo.md`

- **Business Rules – WizardDemo**  
  `../business_rules/business_rules_WizardDemo.md`

- **Roles – WizardDemo**  
  `../roles/roles_WizardDemo.md`