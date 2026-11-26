import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class ProviderEnrollmentPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["ProviderEnrollmentPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "ProviderEnrollmentPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Start"] = {
      strategies: [
        { type: "id", value: "nextButton" },
        { type: "role", value: "Start", role: "button" },
        { type: "aria-labelledby", value: "Start" },
        { type: "label", value: "Start" },
        { type: "xpath", value: "//*[@id=\"modelEditorButtonRow\"]/div[2]/input[3]", anchor: "modelEditorButtonRow" },
        { type: "xpath", value: "//*[@id=\"step1ButtonRow\"]/div[1]/div[2]/input[3]", anchor: "step1ButtonRow" },
        { type: "css", value: "#nextButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#nextButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[3]/div[1]/div[2]/input[3]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Confirm Email"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_EmailAddress" },
        { type: "data-email-msg", value: "Email is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Email has a maximum length of 150 characters." },
        { type: "data-val-regex", value: "Email is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-regex-pattern", value: "^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*@([a-zA-Z0-9]+[\\w-]+\\.)+[a-zA-Z]{1}[a-zA-Z0-9-]{1,62}$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Email is a required field." },
        { type: "data-val-equalto-other", value: "Email addresses do not match." },
        { type: "role", value: "Email The Application Tracking Number will be sent to this address.", role: "textbox" },
        { type: "aria-labelledby", value: "Email The Application Tracking Number will be sent to this address." },
        { type: "label", value: "Email" },
        { type: "name", value: "EnrollmentCreateCredentials.EmailAddress" },
        { type: "exact-text", value: "Email" },
        { type: "text", value: "Email" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.EmailAddress_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.EmailAddress_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_EmailAddress" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.EmailAddress\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Confirm Password"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_Password" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Password has a maximum length of 20 characters." },
        { type: "data-val-regex", value: "Password must be 8 to 20 characters in length, contain a minimum of 1 numeric digit, 1 uppercase letter and 1 lowercase letter. The characters ; * ^ : ~ < > % are not allowed." },
        { type: "data-val-regex-pattern", value: "^(?=.{8,20}$)(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])([^ ;*^:~<>%])*$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Password is a required field." },
        { type: "data-val-equalto-other", value: "Passwords do not match." },
        { type: "role", value: "Password Passwords must be between 8 and 20 characters and include a minimum of one upper case letter, one lower case letter and one numeric digit", role: "textbox" },
        { type: "aria-labelledby", value: "Password Passwords must be between 8 and 20 characters and include a minimum of one upper case letter, one lower case letter and one numeric digit" },
        { type: "label", value: "Password" },
        { type: "name", value: "EnrollmentCreateCredentials.Password" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.Password_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.Password_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[5]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_Password" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.Password\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Provider Reference"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_ProviderReference" },
        { type: "data-val-length-max", value: "Provider Reference has a maximum length of 100 characters." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Provider Reference Enter internal reference information to help you identify the enrollment, should not exceed 100 characters.", role: "textbox" },
        { type: "aria-labelledby", value: "Provider Reference Enter internal reference information to help you identify the enrollment, should not exceed 100 characters." },
        { type: "label", value: "Provider Reference" },
        { type: "name", value: "EnrollmentCreateCredentials.ProviderReference" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.ProviderReference_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.ProviderReference_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[7]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_ProviderReference" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.ProviderReference\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[7]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Register"] = {
      strategies: [
        { type: "id", value: "nextButton" },
        { type: "role", value: "Start", role: "button" },
        { type: "aria-labelledby", value: "Start" },
        { type: "label", value: "Start" },
        { type: "xpath", value: "//*[@id=\"modelEditorButtonRow\"]/div[2]/input[3]", anchor: "modelEditorButtonRow" },
        { type: "xpath", value: "//*[@id=\"step2ButtonRow\"]/div[1]/div[2]/input[3]", anchor: "step2ButtonRow" },
        { type: "css", value: "#nextButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#nextButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/div[2]/input[3]" },
      ],
      component: "none",
    };

    this.fieldStrategies["OK"] = {
      strategies: [
        { type: "id", value: "okButton" },
        { type: "data-dismiss", value: "modal" },
        { type: "xpath", value: "//*[@id=\"msgButtonRow\"]/div[1]/input[1]", anchor: "msgButtonRow" },
        { type: "xpath", value: "//*[@id=\"modalMessagePopup\"]/div[1]/div[2]/div[1]/input[1]", anchor: "modalMessagePopup" },
        { type: "css", value: "#okButton" },
        { type: "css", value: "input#okButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[30]/div[2]/div[1]/div[2]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Individual"] = {
      strategies: [
        { type: "label", value: "Individual" },
        { type: "exact-text", value: "Individual" },
        { type: "text", value: "Individual" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_EnrollmentTypeList_listbox\"]/li[1]/span[1]", anchor: "EnrollmentCriteria_EnrollmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_EnrollmentTypeList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "EnrollmentCriteria_EnrollmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentCriteria_EnrollmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#Provider_OrganizationStructure_OrganizationTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Physician"] = {
      strategies: [
        { type: "label", value: "Physician" },
        { type: "exact-text", value: "Physician" },
        { type: "text", value: "Physician" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_ProviderTypeList_listbox\"]/li[21]/span[1]", anchor: "EnrollmentCriteria_ProviderTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_ProviderTypeList-list\"]/div[3]/ul[1]/li[21]/span[1]", anchor: "EnrollmentCriteria_ProviderTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentCriteria_ProviderTypeList_listbox > li.k-list-item.k-hover:nth-of-type(21) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[2]/div[3]/ul[1]/li[21]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AddressMCE"] = {
      strategies: [
        { type: "label", value: "AddressMCE" },
        { type: "exact-text", value: "AddressMCE" },
        { type: "text", value: "AddressMCE" },
        { type: "xpath", value: "//*[@id=\"b8f44ab9-32d2-495e-bf27-809da682d372\"]/span[1]", anchor: "b8f44ab9-32d2-495e-bf27-809da682d372" },
        { type: "xpath", value: "//*[@id=\"mcoPrograms_listbox\"]/li[1]/span[1]", anchor: "mcoPrograms_listbox" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "li#b8f44ab9-32d2-495e-bf27-809da682d372 > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[28]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["First Name"] = {
      strategies: [
        { type: "id", value: "Provider_ProviderName_PersonName_First" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "First Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "First Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "First Name is a required field." },
        { type: "role", value: "First Name Enter the First Name.", role: "textbox" },
        { type: "aria-labelledby", value: "First Name Enter the First Name." },
        { type: "label", value: "First Name" },
        { type: "name", value: "Provider.ProviderName.PersonName.First" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PersonNameDiscGeneral.First_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Provider.ProviderName.PersonName.First_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.ProviderName.PersonName.First_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameFirst\"]/div[3]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameFirst" },
        { type: "css", value: "#Provider_ProviderName_PersonName_First" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.ProviderName.PersonName.First\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Birth Date"] = {
      strategies: [
        { type: "id", value: "Provider_IndividualProvider_BirthDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "Birth Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-length-max", value: "Birth Date has a maximum length of 10 characters." },
        { type: "data-val-minmax-date", value: "Birth Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-role", value: "datepicker" },
        { type: "data-val-required", value: "Birth Date is a required field." },
        { type: "role", value: "Birth Date Enter the Date of Birth", role: "combobox" },
        { type: "aria-labelledby", value: "Birth Date Enter the Date of Birth" },
        { type: "label", value: "Birth Date" },
        { type: "name", value: "Provider.IndividualProvider.BirthDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "Provider_IndividualProvider_BirthDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.IndividualProvider.BirthDate_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.IndividualProvider.BirthDate_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameSecond\"]/div[1]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameSecond" },
        { type: "css", value: "#Provider_IndividualProvider_BirthDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.IndividualProvider.BirthDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[5]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["NPI"] = {
      strategies: [
        { type: "id", value: "Provider_NationalProviderIdentifier" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "Enter Valid NPI." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "NPI is a required field." },
        { type: "role", value: "NPI Enter the ten digit National Provider Identifier as printed on the NPPES letter.", role: "textbox" },
        { type: "aria-labelledby", value: "NPI Enter the ten digit National Provider Identifier as printed on the NPPES letter." },
        { type: "label", value: "NPI" },
        { type: "name", value: "Provider.NationalProviderIdentifier" },
        { type: "aria-placeholder", value: "0000000000" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.NationalProviderIdentifier_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.NationalProviderIdentifier_parent" },
        { type: "xpath", value: "//*[@id=\"divNPI\"]/div[1]/div[2]/span[1]/input[1]", anchor: "divNPI" },
        { type: "css", value: "#Provider_NationalProviderIdentifier" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.NationalProviderIdentifier\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[7]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["SSN"] = {
      strategies: [
        { type: "id", value: "Provider_TaxIdentification_SSN" },
        { type: "data-val", value: "true" },
        { type: "data-val-redact-regex", value: "Enter a valid SSN." },
        { type: "data-val-regex-pattern", value: "^(.)*$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-widget-type", value: "SSNWithRedact" },
        { type: "data-val-required", value: "SSN is a required field." },
        { type: "role", value: "SSN Enter the Social Security Number.", role: "textbox" },
        { type: "aria-labelledby", value: "SSN Enter the Social Security Number." },
        { type: "label", value: "SSN" },
        { type: "name", value: "Provider.TaxIdentification.SSN" },
        { type: "aria-placeholder", value: "&&&-&&-&&&&" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.TaxIdentification.SSN_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.TaxIdentification.SSN_parent" },
        { type: "xpath", value: "//*[@id=\"divProviderSSNCode\"]/div[1]/div[2]/span[1]/input[1]", anchor: "divProviderSSNCode" },
        { type: "css", value: "#Provider_TaxIdentification_SSN" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.TaxIdentification.SSN\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[11]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["English"] = {
      strategies: [
        { type: "label", value: "English" },
        { type: "exact-text", value: "English" },
        { type: "text", value: "English" },
        { type: "xpath", value: "//*[@id=\"Provider_PreferredCommunicationDetails_LanguageListList_listbox\"]/li[1]/span[1]", anchor: "Provider_PreferredCommunicationDetails_LanguageListList_listbox" },
        { type: "xpath", value: "//*[@id=\"Provider_PreferredCommunicationDetails_LanguageListList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "Provider_PreferredCommunicationDetails_LanguageListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Provider_PreferredCommunicationDetails_LanguageListList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[19]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactContactnameLas"] = {
      strategies: [
        { type: "css", value: "input#ApplicantContact_ContactName_Last" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactContactnameFir"] = {
      strategies: [
        { type: "css", value: "input#ApplicantContact_ContactName_First" },
      ],
      component: "none",
    };

    this.fieldStrategies["Address Line 1"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_Line1" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Address Line 1 has a maximum length of 70 characters." },
        { type: "data-val-regex", value: "Address Line 1 contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Address Line 1 is a required field." },
        { type: "role", value: "Address Line 1 Enter the street Address.", role: "textbox" },
        { type: "aria-labelledby", value: "Address Line 1 Enter the street Address." },
        { type: "label", value: "Address Line 1" },
        { type: "name", value: "ApplicantContact.Address.Line1" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.Line1_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.Line1_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.Line1_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[7]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_Line1" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.Line1\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[7]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["City"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_City" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "City  has a maximum length of 70 characters." },
        { type: "data-val-regex", value: "City  contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "City  is a required field." },
        { type: "role", value: "City Enter the City name.", role: "textbox" },
        { type: "aria-labelledby", value: "City Enter the City name." },
        { type: "label", value: "City" },
        { type: "name", value: "ApplicantContact.Address.City" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.City_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.City_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.City_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[9]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_City" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.City\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[9]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["District of Columbia"] = {
      strategies: [
        { type: "label", value: "District of Columbia" },
        { type: "exact-text", value: "District of Columbia" },
        { type: "text", value: "District of Columbia" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_Address_StatesList_listbox\"]/li[10]/span[1]", anchor: "ApplicantContact_Address_StatesList_listbox" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_Address_StatesList-list\"]/div[3]/ul[1]/li[10]/span[1]", anchor: "ApplicantContact_Address_StatesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ApplicantContact_Address_StatesList_listbox > li.k-list-item.k-hover:nth-of-type(10) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[10]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ZIP Code/ Postal Code"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_PostalCode" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "ZIP Code/ Postal Code contains invalid numbers. The value needs to be in the format nnnnn or nnnnn-nnnn." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)(?!00000)[0-9]{5}[- /]?([0-9]{4})?$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "ZIP Code/ Postal Code is a required field." },
        { type: "role", value: "ZIP Code/ Postal Code Enter Zip Code / Postal Code", role: "textbox" },
        { type: "aria-labelledby", value: "ZIP Code/ Postal Code Enter Zip Code / Postal Code" },
        { type: "label", value: "ZIP Code/ Postal Code" },
        { type: "name", value: "ApplicantContact.Address.PostalCode" },
        { type: "aria-placeholder", value: "00000-0000" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.PostalCode_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.PostalCode_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[12]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_PostalCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.PostalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[12]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Work"] = {
      strategies: [
        { type: "label", value: "Work" },
        { type: "exact-text", value: "Work" },
        { type: "text", value: "Work" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_PhoneNumberTypeList_listbox\"]/li[7]/span[1]", anchor: "ApplicantContact_PhoneNumberTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_PhoneNumberTypeList-list\"]/div[3]/ul[1]/li[7]/span[1]", anchor: "ApplicantContact_PhoneNumberTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ApplicantContact_PhoneNumberTypeList_listbox > li.k-list-item.k-hover:nth-of-type(7) > span.k-list-item-text" },
        { type: "css", value: "ul#PhoneTypeList_listbox > li.k-list-item.k-hover:nth-of-type(7) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[23]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[7]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Phone Number"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_PhoneNumber_PhoneNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "Enter Valid Phone Number." },
        { type: "data-val-regex-pattern", value: "^(?!(^\\(?(0{3})\\)?( |-|\\.)?0{3}( |-|\\.)?0{4}$))(^\\(?(\\d{3,3})\\)?( |-|\\.)?\\d{3,3}( |-|\\.)?\\d{4,4}$)" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "Phone Number is a required field." },
        { type: "role", value: "Phone Number Enter Telephone Number including area code", role: "textbox" },
        { type: "aria-labelledby", value: "Phone Number Enter Telephone Number including area code" },
        { type: "label", value: "Phone Number" },
        { type: "name", value: "ApplicantContact.PhoneNumber.PhoneNumber" },
        { type: "aria-placeholder", value: "000-000-0000" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PhoneNumber.PhoneNumber_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.PhoneNumber.PhoneNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.PhoneNumber.PhoneNumber_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[14]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_PhoneNumber_PhoneNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.PhoneNumber.PhoneNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[14]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Email Address"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_EmailAddress" },
        { type: "data-email-msg", value: "Email Address is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-length-max", value: "Email Address has a maximum length of 150 characters." },
        { type: "data-val-regex", value: "Email Address is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-regex-pattern", value: "^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*@([a-zA-Z0-9]+[\\w-]+\\.)+[a-zA-Z]{1}[a-zA-Z0-9-]{1,62}$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "Email Address is a required field." },
        { type: "role", value: "Email Address Enter the primary Email Address.", role: "textbox" },
        { type: "aria-labelledby", value: "Email Address Enter the primary Email Address." },
        { type: "label", value: "Email Address" },
        { type: "name", value: "ApplicantContact.EmailAddress" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.EmailAddress_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.EmailAddress_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[18]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_EmailAddress" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.EmailAddress\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[18]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactEmailaddressco"] = {
      strategies: [
        { type: "css", value: "input#ApplicantContact_EmailAddressConfirmation" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ApplicantcontactEmaiOption"] = {
      strategies: [
        { type: "css", value: "getByText('Email')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Save and Continue"] = {
      strategies: [
        { type: "id", value: "tocBtnNext" },
        { type: "role", value: "Save and Continue", role: "button" },
        { type: "aria-labelledby", value: "Save and Continue" },
        { type: "label", value: "Save and Continue" },
        { type: "xpath", value: "//*[@id=\"tocButtonRow\"]/div[2]/input[2]", anchor: "tocButtonRow" },
        { type: "xpath", value: "//*[@id=\"toc\"]/div[2]/div[5]/div[1]/div[2]/input[2]", anchor: "toc" },
        { type: "css", value: "#tocBtnNext" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "input#tocBtnNext" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[2]/div[5]/div[1]/div[2]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Add New Specialty"] = {
      strategies: [
        { type: "data-card-role", value: "cardaddbutton" },
        { type: "label", value: "Add New Specialty" },
        { type: "exact-text", value: "Add New Specialty" },
        { type: "text", value: "Add New Specialty" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId\"]/input[9]", anchor: "SpecailtyCardsId" },
        { type: "xpath", value: "//*[@id=\"divSpecialties\"]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/input[9]", anchor: "divSpecialties" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "div#SpecailtyCardsId > input.k-button.primary-button:nth-of-type(9)" },
        { type: "css", value: "a.card-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/input[9]" },
      ],
      component: "none",
    };

    this.fieldStrategies["select a value..."] = {
      strategies: [
        { type: "role", value: "State Select the State name.", role: "combobox" },
        { type: "label", value: "select a value..." },
        { type: "aria-labelledby", value: "State Select the State name." },
        { type: "exact-text", value: "select a value..." },
        { type: "text", value: "select a value..." },
        { type: "aria-expanded", value: "false" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-controls", value: "Address_StatesList_listbox" },
        { type: "aria-busy", value: "false" },
        { type: "aria-describedby", value: "bf497762-f2ee-46b1-b3d2-9fe22c622c08" },
        { type: "aria-activedescendant", value: "0736f8f4-5c74-439d-b9cb-444fd9b78677" },
        { type: "xpath", value: "//*[@id=\"260f4ed4-8d73-4a51-b557-389897efd886\"]/span[1]", anchor: "260f4ed4-8d73-4a51-b557-389897efd886" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_parent\"]/div[2]/span[1]/span[1]/span[1]", anchor: "SpecialtyCodeListList_parent" },
        { type: "css", value: "span.k-input-value-text" },
        { type: "css", value: "span#260f4ed4-8d73-4a51-b557-389897efd886 > span.k-input-value-text" },
        { type: "css", value: "span#44a6290e-6fa7-4f7a-9741-4149c4ad1b94 > span.k-input-value-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[2]/span[1]/span[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Make Primary"] = {
      strategies: [
        { type: "id", value: "IsPrimary" },
        { type: "data-role", value: "checkbox" },
        { type: "role", value: "Make Primary", role: "checkbox" },
        { type: "label", value: "Make Primary" },
        { type: "name", value: "IsPrimary" },
        { type: "aria-describedby", value: "IsPrimaryHelpDesc" },
        { type: "xpath", value: "//*[@id=\"IsPrimary_parent\"]/div[2]/span[1]/input[1]", anchor: "IsPrimary_parent" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[1]/div[2]/span[1]/input[1]", anchor: "ViewSpecialityForm" },
        { type: "css", value: "#IsPrimary" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"IsPrimary\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["316-Family Practitioner"] = {
      strategies: [
        { type: "label", value: "316-Family Practitioner" },
        { type: "exact-text", value: "316-Family Practitioner" },
        { type: "text", value: "316-Family Practitioner" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_listbox\"]/li[8]/span[1]", anchor: "SpecialtyCodeListList_listbox" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList-list\"]/div[3]/ul[1]/li[8]/span[1]", anchor: "SpecialtyCodeListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#SpecialtyCodeListList_listbox > li.k-list-item.k-hover:nth-of-type(8) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[8]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Effective Date"] = {
      strategies: [
        { type: "id", value: "EffectiveDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "Effective Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-length-max", value: "Effective Date has a maximum length of 10 characters." },
        { type: "data-val-minmax-date", value: "Effective Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-val-required", value: "Effective Date is a required field." },
        { type: "data-role", value: "datepicker" },
        { type: "role", value: "Effective Date Enter the date on which the specialty designation began.", role: "combobox" },
        { type: "aria-labelledby", value: "Effective Date Enter the date on which the specialty designation began." },
        { type: "label", value: "Effective Date" },
        { type: "name", value: "EffectiveDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "EffectiveDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "xpath", value: "//*[@id=\"EffectiveDate_parent\"]/div[2]/span[1]/input[1]", anchor: "EffectiveDate_parent" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[4]/div[2]/span[1]/input[1]", anchor: "ViewSpecialityForm" },
        { type: "css", value: "#EffectiveDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EffectiveDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Save"] = {
      strategies: [
        { type: "id", value: "ViewSpecialityFormSaveButton" },
        { type: "role", value: "Save", role: "button" },
        { type: "aria-labelledby", value: "Save" },
        { type: "label", value: "Save" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityFormButtonRow\"]/span[1]/input[2]", anchor: "ViewSpecialityFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"SpecialityButtonSection\"]/div[1]/span[1]/input[2]", anchor: "SpecialityButtonSection" },
        { type: "css", value: "#ViewSpecialityFormSaveButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#ViewSpecialityFormSaveButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[5]/div[1]/span[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["207Q00000X - Family Medicine Physician"] = {
      strategies: [
        { type: "label", value: "207Q00000X - Family Medicine Physician" },
        { type: "exact-text", value: "207Q00000X - Family Medicine Physician" },
        { type: "text", value: "207Q00000X - Family Medicine Physician" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_lnk_AddNewSpecialty"] = {
      strategies: [
        { type: "css", value: "div#SpecailtyCardsId2 > div.row.card-link-container:nth-of-type(2) > a.card-link" },
      ],
      component: "none",
    };

    this.fieldStrategies["310-Allergist"] = {
      strategies: [
        { type: "label", value: "310-Allergist" },
        { type: "exact-text", value: "310-Allergist" },
        { type: "text", value: "310-Allergist" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_listbox\"]/li[2]/span[1]", anchor: "SpecialtyCodeListList_listbox" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "SpecialtyCodeListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#SpecialtyCodeListList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_TypeHereToSearch"] = {
      strategies: [
        { type: "css", value: "div.k-animation-container.k-animation-container-shown:nth-of-type(23) > div.k-child-animation-container > div.k-list-container.k-popup > div.k-list-filter:nth-of-type(1) > span.k-searchbox.k-input > input.k-input-inner" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["207K00000X - Allergy & Immunology Physician"] = {
      strategies: [
        { type: "label", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "exact-text", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "text", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption2"] = {
      strategies: [
        { type: "css", value: "getByText('310-Allergist')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption3"] = {
      strategies: [
        { type: "css", value: "getByText('207K00000X - Allergy & Immunology Physician')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Create New"] = {
      strategies: [
        { type: "id", value: "taxonomyGridAddButton" },
        { type: "data-role", value: "button" },
        { type: "role", value: "Create New", role: "button" },
        { type: "label", value: "Create New" },
        { type: "exact-text", value: "Create New" },
        { type: "text", value: "Create New" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"taxonomyGrid\"]/div[1]/div[1]/button[1]", anchor: "taxonomyGrid" },
        { type: "xpath", value: "//*[@id=\"divSpecialities\"]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[1]/div[1]/button[1]", anchor: "divSpecialities" },
        { type: "css", value: "#taxonomyGridAddButton" },
        { type: "css", value: "button.k-focus" },
        { type: "css", value: "button#taxonomyGridAddButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["101YP1600X - Pastoral Counselor"] = {
      strategies: [
        { type: "label", value: "101YP1600X - Pastoral Counselor" },
        { type: "exact-text", value: "101YP1600X - Pastoral Counselor" },
        { type: "text", value: "101YP1600X - Pastoral Counselor" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption5"] = {
      strategies: [
        { type: "css", value: "getByText('101YP1600X - Pastoral Counselor')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Delete Card"] = {
      strategies: [
        { type: "data-role", value: "tooltip" },
        { type: "role", value: "Delete Card", role: "button" },
        { type: "aria-label", value: "Delete Card" },
        { type: "label", value: "Delete Card" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId3\"]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]", anchor: "SpecailtyCardsId3" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]", anchor: "SpecailtyCardsId" },
        { type: "css", value: "span.fa-solid.fa-trash-can.card-title-tools-icon-spacer" },
        { type: "css", value: "div.card-container-frame:nth-of-type(1) > div.card-container > div.card-detail > div.row.display-flex:nth-of-type(1) > div.card-title-tools:nth-of-type(2) > span.fa-solid.fa-trash-can:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Edit"] = {
      strategies: [
        { type: "id", value: "edit-btn" },
        { type: "role", value: "Edit", role: "button" },
        { type: "aria-label", value: "Edit" },
        { type: "label", value: "Edit" },
        { type: "xpath", value: "//*[@id=\"taxonomyGrid_active_cell\"]/div[1]/button[1]", anchor: "taxonomyGrid_active_cell" },
        { type: "xpath", value: "//*[@id=\"caf79827-b99b-4a6d-80c3-27fc7be32e96\"]/tr[2]/td[4]/div[1]/button[1]", anchor: "caf79827-b99b-4a6d-80c3-27fc7be32e96" },
        { type: "css", value: "button.k-grid-Edit.fa-solid.fa-square-pen" },
        { type: "css", value: "td#taxonomyGrid_active_cell > div > button.k-grid-Edit.fa-solid" },
        { type: "css", value: "#edit-btn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[3]/div[1]/table[1]/tbody[1]/tr[2]/td[4]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Delete"] = {
      strategies: [
        { type: "id", value: "TaxonomyDeleteButton" },
        { type: "xpath", value: "//*[@id=\"TaxonomyEditFormButtonRow\"]/input[1]", anchor: "TaxonomyEditFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"taxonomyEditButtons\"]/div[1]/input[1]", anchor: "taxonomyEditButtons" },
        { type: "css", value: "#TaxonomyDeleteButton" },
        { type: "css", value: "input.cancel.btn-spacer-right" },
        { type: "css", value: "input#TaxonomyDeleteButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[2]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_Isprimarylocation"] = {
      strategies: [
        { type: "css", value: "input#IsPrimaryLocation" },
      ],
      component: "none",
    };

    this.fieldStrategies["Location Name"] = {
      strategies: [
        { type: "id", value: "LocationIdentity_Name" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Location Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Location Name contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-val-required", value: "Location Name is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Location Name Enter the Service Location name.", role: "textbox" },
        { type: "aria-labelledby", value: "Location Name Enter the Service Location name." },
        { type: "label", value: "Location Name" },
        { type: "name", value: "LocationIdentity.Name" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"LocationIdentity.Name_parent\"]/div[2]/span[1]/input[1]", anchor: "LocationIdentity.Name_parent" },
        { type: "xpath", value: "//*[@id=\"serviceLocationAddressForm\"]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[3]/div[2]/span[1]/input[1]", anchor: "serviceLocationAddressForm" },
        { type: "css", value: "#LocationIdentity_Name" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LocationIdentity.Name\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_PersonnameLast"] = {
      strategies: [
        { type: "css", value: "input#PersonName_Last" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_PersonnameFirst"] = {
      strategies: [
        { type: "css", value: "input#PersonName_First" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_AddressLine1"] = {
      strategies: [
        { type: "css", value: "input#Address_Line1" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_AddressCity"] = {
      strategies: [
        { type: "css", value: "input#Address_City" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Texas"] = {
      strategies: [
        { type: "label", value: "Texas" },
        { type: "exact-text", value: "Texas" },
        { type: "text", value: "Texas" },
        { type: "xpath", value: "//*[@id=\"Address_StatesList_listbox\"]/li[48]/span[1]", anchor: "Address_StatesList_listbox" },
        { type: "xpath", value: "//*[@id=\"Address_StatesList-list\"]/div[3]/ul[1]/li[48]/span[1]", anchor: "Address_StatesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Address_StatesList_listbox > li.k-list-item.k-hover:nth-of-type(48) > span.k-list-item-text" },
        { type: "css", value: "ul#StateList_listbox > li.k-list-item.k-hover:nth-of-type(48) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[48]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_AddressPostalcode"] = {
      strategies: [
        { type: "css", value: "input#Address_PostalCode" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Travis"] = {
      strategies: [
        { type: "label", value: "Travis" },
        { type: "exact-text", value: "Travis" },
        { type: "text", value: "Travis" },
        { type: "xpath", value: "//*[@id=\"Address_CountyList_listbox\"]/li[227]/span[1]", anchor: "Address_CountyList_listbox" },
        { type: "xpath", value: "//*[@id=\"Address_CountyList-list\"]/div[3]/ul[1]/li[227]/span[1]", anchor: "Address_CountyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Address_CountyList_listbox > li.k-list-item.k-hover:nth-of-type(227) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[227]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Emailaddress"] = {
      strategies: [
        { type: "css", value: "input#EmailAddress" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Emailaddressconfirmation"] = {
      strategies: [
        { type: "css", value: "input#EmailAddressConfirmation" },
      ],
      component: "none",
    };

    this.fieldStrategies["What are your after-hour arrangements?"] = {
      strategies: [
        { type: "id", value: "ServiceLocation_ServiceLocHoursAfter_HoursAfterAnswer" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "What are your after-hour arrangements? has a maximum length of 200 characters." },
        { type: "data-val-regex", value: "What are your after-hour arrangements? contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-val-required", value: "What are your after-hour arrangements? is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "What are your after-hour arrangements? Enter your after-hour arrangements", role: "textbox" },
        { type: "aria-labelledby", value: "What are your after-hour arrangements? Enter your after-hour arrangements" },
        { type: "label", value: "What are your after-hour arrangements?" },
        { type: "name", value: "ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer_parent\"]/div[2]/span[1]/input[1]", anchor: "ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer_parent" },
        { type: "xpath", value: "//*[@id=\"serLocationAdd\"]/div[6]/div[2]/span[1]/input[1]", anchor: "serLocationAdd" },
        { type: "css", value: "#ServiceLocation_ServiceLocHoursAfter_HoursAfterAnswer" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[18]/div[1]/div[4]/div[1]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ServicelocationServiOption"] = {
      strategies: [
        { type: "css", value: "getByText('Work')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_PhonenumberPhonenumber"] = {
      strategies: [
        { type: "css", value: "input#PhoneNumber_PhoneNumber" },
      ],
      component: "none",
    };

    this.fieldStrategies["Phone Extension"] = {
      strategies: [
        { type: "id", value: "PhoneNumber_PhoneExtension" },
        { type: "data-val-length-max", value: "Phone Extension has a maximum length of 5 characters." },
        { type: "data-val-regex", value: "Enter Valid Phone Extension Number" },
        { type: "data-val-regex-pattern", value: "^(?!(^0{0,5}$))(^[0-9]{1,5}$)" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Phone Extension Enter a Telephone Number Extension, if required", role: "textbox" },
        { type: "aria-labelledby", value: "Phone Extension Enter a Telephone Number Extension, if required" },
        { type: "label", value: "Phone Extension" },
        { type: "name", value: "PhoneNumber.PhoneExtension" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"PhoneNumber.PhoneExtension_parent\"]/div[2]/span[1]/input[1]", anchor: "PhoneNumber.PhoneExtension_parent" },
        { type: "xpath", value: "//*[@id=\"ServiceLocationPhoneNumbersEditForm\"]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "ServiceLocationPhoneNumbersEditForm" },
        { type: "css", value: "#PhoneNumber_PhoneExtension" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"PhoneNumber.PhoneExtension\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[3]/form[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Monday"] = {
      strategies: [
        { type: "label", value: "Monday" },
        { type: "exact-text", value: "Monday" },
        { type: "text", value: "Monday" },
        { type: "xpath", value: "//*[@id=\"DayList_listbox\"]/li[2]/span[1]", anchor: "DayList_listbox" },
        { type: "xpath", value: "//*[@id=\"DayList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "DayList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#DayList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[20]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["09:00 AM"] = {
      strategies: [
        { type: "label", value: "09:00 AM" },
        { type: "exact-text", value: "09:00 AM" },
        { type: "text", value: "09:00 AM" },
        { type: "xpath", value: "//*[@id=\"FromHoursList_listbox\"]/li[38]/span[1]", anchor: "FromHoursList_listbox" },
        { type: "xpath", value: "//*[@id=\"FromHoursList-list\"]/div[3]/ul[1]/li[38]/span[1]", anchor: "FromHoursList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#FromHoursList_listbox > li.k-list-item.k-hover:nth-of-type(38) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[38]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["09:45 AM"] = {
      strategies: [
        { type: "label", value: "09:45 AM" },
        { type: "exact-text", value: "09:45 AM" },
        { type: "text", value: "09:45 AM" },
        { type: "xpath", value: "//*[@id=\"ToHoursList_listbox\"]/li[40]/span[1]", anchor: "ToHoursList_listbox" },
        { type: "xpath", value: "//*[@id=\"ToHoursList-list\"]/div[3]/ul[1]/li[40]/span[1]", anchor: "ToHoursList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ToHoursList_listbox > li.k-list-item.k-hover:nth-of-type(40) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[22]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[40]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option4"] = {
      strategies: [
        { type: "css", value: "getByText('Work')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Accepting new patients"] = {
      strategies: [
        { type: "label", value: "Accepting new patients" },
        { type: "exact-text", value: "Accepting new patients" },
        { type: "text", value: "Accepting new patients" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox\"]/li[2]/span[1]", anchor: "ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["No Restrictions"] = {
      strategies: [
        { type: "label", value: "No Restrictions" },
        { type: "exact-text", value: "No Restrictions" },
        { type: "text", value: "No Restrictions" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox\"]/li[3]/span[1]", anchor: "ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocationPreferedGender_GenderList-list\"]/div[3]/ul[1]/li[3]/span[1]", anchor: "ServiceLocation_ServiceLocationPreferedGender_GenderList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Cancel"] = {
      strategies: [
        { type: "id", value: "CancelAndResetButton" },
        { type: "role", value: "Cancel", role: "button" },
        { type: "aria-labelledby", value: "Cancel" },
        { type: "label", value: "Cancel" },
        { type: "xpath", value: "//*[@id=\"AddressSearchFormButtonRow\"]/input[1]", anchor: "AddressSearchFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"SuggestedAddressButtonSection\"]/div[1]/input[1]", anchor: "SuggestedAddressButtonSection" },
        { type: "css", value: "#CancelAndResetButton" },
        { type: "css", value: "input.cancel.btn-spacer-right" },
        { type: "css", value: "input#CancelAndResetButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[18]/div[2]/div[1]/div[1]/div[6]/form[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[3]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Same as Service Location"] = {
      strategies: [
        { type: "id", value: "LocationPayTo_LocationModel_Address_CopyAddressInPayTo" },
        { type: "data-role", value: "checkbox" },
        { type: "role", value: "Same as Service Location", role: "checkbox" },
        { type: "label", value: "Same as Service Location" },
        { type: "name", value: "LocationPayTo.LocationModel.Address.CopyAddressInPayTo" },
        { type: "aria-describedby", value: "LocationPayTo_LocationModel_Address_CopyAddressInPayToHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"LocationModel.Address.CopyAddressInPayTo_parent\"]/div[2]/span[1]/input[1]", anchor: "LocationModel.Address.CopyAddressInPayTo_parent" },
        { type: "xpath", value: "//*[@id=\"divAddresssPayToPersonInfo\"]/div[2]/div[2]/span[1]/input[1]", anchor: "divAddresssPayToPersonInfo" },
        { type: "css", value: "#LocationPayTo_LocationModel_Address_CopyAddressInPayTo" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"LocationPayTo.LocationModel.Address.CopyAddressInPayTo\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_LocationpaytoLocationmodelCopy"] = {
      strategies: [
        { type: "css", value: "input#LocationPayTo_LocationModel_CopyContactInformationInPayTo" },
      ],
      component: "none",
    };

    this.fieldStrategies["Service Location"] = {
      strategies: [
        { type: "label", value: "Service Location" },
        { type: "exact-text", value: "Service Location" },
        { type: "text", value: "Service Location" },
        { type: "xpath", value: "//*[@id=\"LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox\"]/li[1]/span[1]", anchor: "LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox" },
        { type: "xpath", value: "//*[@id=\"LocationMailTo_LocationModel_Address_AddressCopiedFromList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "LocationMailTo_LocationModel_Address_AddressCopiedFromList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#LocationMailTo_LocationModel_ContactInformationCopiedFromList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[18]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option6"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option7"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option8"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option9"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option10"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option11"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option12"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option13"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option14"] = {
      strategies: [
        { type: "css", value: "getByText('Service Location')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Maximum Medicaid Member Count"] = {
      strategies: [
        { type: "id", value: "MaximumMedicaidMemberCount" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Maximum Medicaid Member Count has a maximum length of 7 characters." },
        { type: "data-val-number", value: "Maximum Medicaid Member Count is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Maximum Medicaid Member Count is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Maximum Medicaid Member Count is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Maximum Medicaid Member Count Maximum Medicaid Member Count", role: "textbox" },
        { type: "aria-labelledby", value: "Maximum Medicaid Member Count Maximum Medicaid Member Count" },
        { type: "label", value: "Maximum Medicaid Member Count" },
        { type: "name", value: "MaximumMedicaidMemberCount" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"MaximumMedicaidMemberCount_parent\"]/div[2]/span[1]/input[1]", anchor: "MaximumMedicaidMemberCount_parent" },
        { type: "xpath", value: "//*[@id=\"ViewCapacityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "ViewCapacityForm" },
        { type: "css", value: "#MaximumMedicaidMemberCount" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"MaximumMedicaidMemberCount\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_MaximummedicaidmembeOption"] = {
      strategies: [
        { type: "css", value: "getByText('Individual')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Sole Proprietor"] = {
      strategies: [
        { type: "label", value: "Sole Proprietor" },
        { type: "exact-text", value: "Sole Proprietor" },
        { type: "text", value: "Sole Proprietor" },
        { type: "xpath", value: "//*[@id=\"Provider_OrganizationStructure_TaxclassificationTypesList_listbox\"]/li[6]/span[1]", anchor: "Provider_OrganizationStructure_TaxclassificationTypesList_listbox" },
        { type: "xpath", value: "//*[@id=\"Provider_OrganizationStructure_TaxclassificationTypesList-list\"]/div[3]/ul[1]/li[6]/span[1]", anchor: "Provider_OrganizationStructure_TaxclassificationTypesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Provider_OrganizationStructure_TaxclassificationTypesList_listbox > li.k-list-item.k-hover:nth-of-type(6) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[8]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[6]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["License Number"] = {
      strategies: [
        { type: "id", value: "LicenseNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "License Number has a maximum length of 15 characters." },
        { type: "data-val-regex", value: "License Number is restricted to alphanumeric characters and special characters. Allowed characters are\u00a0[A-Z], [a-z], [0-9], @, #, &, $, ,(comma), .(dot), -, +, =, \u2018,\u201d." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)[A-Za-z0-9'\",@#&$().+=\\-][A-Za-z0-9'\",@#&$().+=\\-]*$" },
        { type: "data-val-required", value: "License Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "License Number Enter the provider's license number.", role: "textbox" },
        { type: "aria-labelledby", value: "License Number Enter the provider's license number." },
        { type: "label", value: "License Number" },
        { type: "name", value: "LicenseNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"LicenseNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "LicenseNumber_parent" },
        { type: "xpath", value: "//*[@id=\"LicenseEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "LicenseEditForm" },
        { type: "css", value: "#LicenseNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LicenseNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Florida"] = {
      strategies: [
        { type: "label", value: "Florida" },
        { type: "exact-text", value: "Florida" },
        { type: "text", value: "Florida" },
        { type: "xpath", value: "//*[@id=\"StateList_listbox\"]/li[11]/span[1]", anchor: "StateList_listbox" },
        { type: "xpath", value: "//*[@id=\"StateList-list\"]/div[3]/ul[1]/li[11]/span[1]", anchor: "StateList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#StateList_listbox > li.k-list-item.k-hover:nth-of-type(11) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[11]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["OTHER - OTHER"] = {
      strategies: [
        { type: "label", value: "OTHER - OTHER" },
        { type: "exact-text", value: "OTHER - OTHER" },
        { type: "text", value: "OTHER - OTHER" },
        { type: "xpath", value: "//*[@id=\"LicenseBoardList_listbox\"]/li[1]/span[1]", anchor: "LicenseBoardList_listbox" },
        { type: "xpath", value: "//*[@id=\"LicenseBoardList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "LicenseBoardList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LicenseBoardList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Licenseeffectivedate"] = {
      strategies: [
        { type: "css", value: "input#LicenseEffectiveDate" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["End Date"] = {
      strategies: [
        { type: "id", value: "LicenseExpirationDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "End Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-minmax-date", value: "End Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-val-required", value: "End Date is a required field." },
        { type: "data-role", value: "datepicker" },
        { type: "data-val-length-max", value: "End Date has a maximum length of 10 characters." },
        { type: "role", value: "End Date Enter the date on which the license expires.", role: "combobox" },
        { type: "aria-labelledby", value: "End Date Enter the date on which the license expires." },
        { type: "label", value: "End Date" },
        { type: "name", value: "LicenseExpirationDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "LicenseExpirationDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "xpath", value: "//*[@id=\"LicenseExpirationDate_parent\"]/div[2]/span[1]/input[1]", anchor: "LicenseExpirationDate_parent" },
        { type: "xpath", value: "//*[@id=\"LicenseEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]", anchor: "LicenseEditForm" },
        { type: "css", value: "#LicenseExpirationDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LicenseExpirationDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["DEA Number"] = {
      strategies: [
        { type: "id", value: "DEANumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "DEA Number has a maximum length of 9 characters." },
        { type: "data-val-regex", value: "DEA Number is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-val-required", value: "DEA Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "DEA Number Enter the provider's Drug Enforcement Agency license number.", role: "textbox" },
        { type: "aria-labelledby", value: "DEA Number Enter the provider's Drug Enforcement Agency license number." },
        { type: "label", value: "DEA Number" },
        { type: "name", value: "DEANumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"DEANumber_parent\"]/div[2]/span[1]/input[1]", anchor: "DEANumber_parent" },
        { type: "xpath", value: "//*[@id=\"DEAEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "DEAEditForm" },
        { type: "css", value: "#DEANumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"DEANumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Enddate"] = {
      strategies: [
        { type: "css", value: "input#EndDate" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["No"] = {
      strategies: [
        { type: "id", value: "Provider_MedicaidPrograms_MedicaidProgramQuestionValue_IDNo" },
        { type: "role", value: "No", role: "radio" },
        { type: "label", value: "No" },
        { type: "name", value: "Provider.MedicaidPrograms.MedicaidProgramQuestionValue.ID" },
        { type: "aria-describedby", value: "Provider_MedicaidPrograms_MedicaidProgramQuestionValueHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.MedicaidPrograms.MedicaidProgramQuestionValue_parent\"]/div[2]/div[1]/span[2]/input[1]", anchor: "Provider.MedicaidPrograms.MedicaidProgramQuestionValue_parent" },
        { type: "xpath", value: "//*[@id=\"divEnrollmentParticipationForNewGrid\"]/div[3]/div[1]/div[1]/div[2]/div[1]/span[2]/input[1]", anchor: "divEnrollmentParticipationForNewGrid" },
        { type: "css", value: "#Provider_MedicaidPrograms_MedicaidProgramQuestionValue_IDNo" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"Provider.MedicaidPrograms.MedicaidProgramQuestionValue.ID\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[7]/div[3]/div[1]/div[1]/div[2]/div[1]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_LicensenumberOption3"] = {
      strategies: [
        { type: "css", value: "getByText('Texas')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_LicensenumberOption4"] = {
      strategies: [
        { type: "css", value: "getByText('OTHER - OTHER')" },
      ],
      component: "none",
    };

    this.fieldStrategies["CLIA Number"] = {
      strategies: [
        { type: "id", value: "CliaNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "CLIA Number has a maximum length of 10 characters." },
        { type: "data-val-regex", value: "CLIA Number is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-val-required", value: "CLIA Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "CLIA Number Enter the CLIA number.", role: "textbox" },
        { type: "aria-labelledby", value: "CLIA Number Enter the CLIA number." },
        { type: "label", value: "CLIA Number" },
        { type: "name", value: "CliaNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CliaNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "CliaNumber_parent" },
        { type: "xpath", value: "//*[@id=\"CLIACertificationEditForm\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "CLIACertificationEditForm" },
        { type: "css", value: "#CliaNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CliaNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["2 - Waiver"] = {
      strategies: [
        { type: "label", value: "2 - Waiver" },
        { type: "exact-text", value: "2 - Waiver" },
        { type: "text", value: "2 - Waiver" },
        { type: "xpath", value: "//*[@id=\"CertificationTypeList_listbox\"]/li[1]/span[1]", anchor: "CertificationTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"CertificationTypeList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "CertificationTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#CertificationTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Cliaeffectivedate"] = {
      strategies: [
        { type: "css", value: "input#CliaEffectiveDate" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Cliaenddate"] = {
      strategies: [
        { type: "css", value: "input#CliaEndDate" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["Professional Liability"] = {
      strategies: [
        { type: "label", value: "Professional Liability" },
        { type: "exact-text", value: "Professional Liability" },
        { type: "text", value: "Professional Liability" },
        { type: "xpath", value: "//*[@id=\"TypeOfCarrierList_listbox\"]/li[1]/span[1]", anchor: "TypeOfCarrierList_listbox" },
        { type: "xpath", value: "//*[@id=\"TypeOfCarrierList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "TypeOfCarrierList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TypeOfCarrierList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Name of Carrier"] = {
      strategies: [
        { type: "id", value: "CarrierName" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Name of Carrier has a maximum length of 100 characters." },
        { type: "data-val-regex", value: "Name of Carrier contains invalid characters. Acceptable characters are [A-Z] [a-z] [0-9] Space ! @ $ & ( ) _ + - \" ' , . ? # /." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9_'\".?!,()\\-+@&$#/])([\\sA-Za-z0-9_'\".?!,()\\-+@&$#/])+$" },
        { type: "data-val-required", value: "Name of Carrier is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Name of Carrier Name of Carrier", role: "textbox" },
        { type: "aria-labelledby", value: "Name of Carrier Name of Carrier" },
        { type: "label", value: "Name of Carrier" },
        { type: "name", value: "CarrierName" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CarrierName_parent\"]/div[2]/span[1]/input[1]", anchor: "CarrierName_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[2]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CarrierName" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CarrierName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Policy Number"] = {
      strategies: [
        { type: "id", value: "PolicyNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Policy Number has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Policy Number is restricted to alphanumeric characters and special characters. Allowed characters are [A-Z], [a-z], [0-9], @, #, &, $, ,(comma), .(dot), -, +, =, \u2018,\u201d.]" },
        { type: "data-val-regex-pattern", value: "^(?!0+$)[A-Za-z0-9'\",@#&$().+=\\-][A-Za-z0-9'\",@#&$().+=\\-]*$" },
        { type: "data-val-required", value: "Policy Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Policy Number Policy Number", role: "textbox" },
        { type: "aria-labelledby", value: "Policy Number Policy Number" },
        { type: "label", value: "Policy Number" },
        { type: "name", value: "PolicyNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"PolicyNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "PolicyNumber_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#PolicyNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"PolicyNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Coverage Amount Aggregate"] = {
      strategies: [
        { type: "id", value: "CoverageAmountAggregate" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Coverage Amount Aggregate has a maximum length of 11 characters." },
        { type: "data-val-number", value: "Coverage Amount Aggregate is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Coverage Amount Aggregate is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Coverage Amount Aggregate is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Coverage Amount Aggregate Coverage Amount Aggregate", role: "textbox" },
        { type: "aria-labelledby", value: "Coverage Amount Aggregate Coverage Amount Aggregate" },
        { type: "label", value: "Coverage Amount Aggregate" },
        { type: "name", value: "CoverageAmountAggregate" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CoverageAmountAggregate_parent\"]/div[2]/span[1]/input[1]", anchor: "CoverageAmountAggregate_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[4]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CoverageAmountAggregate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CoverageAmountAggregate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Coverage Amount Per Occurrence"] = {
      strategies: [
        { type: "id", value: "CoverageAmountPerOccurrence" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Coverage Amount Per Occurrence has a maximum length of 11 characters." },
        { type: "data-val-number", value: "Coverage Amount Per Occurrence is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Coverage Amount Per Occurrence is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Coverage Amount Per Occurrence is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Coverage Amount Per Occurrence Coverage Amount Per Occurrence", role: "textbox" },
        { type: "aria-labelledby", value: "Coverage Amount Per Occurrence Coverage Amount Per Occurrence" },
        { type: "label", value: "Coverage Amount Per Occurrence" },
        { type: "name", value: "CoverageAmountPerOccurrence" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CoverageAmountPerOccurrence_parent\"]/div[2]/span[1]/input[1]", anchor: "CoverageAmountPerOccurrence_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CoverageAmountPerOccurrence" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CoverageAmountPerOccurrence\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Add New Language"] = {
      strategies: [
        { type: "data-card-role", value: "cardaddbutton" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"LanguageId\"]/input[9]", anchor: "LanguageId" },
        { type: "xpath", value: "//*[@id=\"divLanguagesSpoken\"]/div[3]/div[1]/input[9]", anchor: "divLanguagesSpoken" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "div#LanguageId > input.k-button.primary-button:nth-of-type(9)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[2]/div[2]/div[3]/div[1]/input[9]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Spanish"] = {
      strategies: [
        { type: "label", value: "Spanish" },
        { type: "exact-text", value: "Spanish" },
        { type: "text", value: "Spanish" },
        { type: "xpath", value: "//*[@id=\"LanguageSpokenTypesList_listbox\"]/li[4]/span[1]", anchor: "LanguageSpokenTypesList_listbox" },
        { type: "xpath", value: "//*[@id=\"LanguageSpokenTypesList-list\"]/div[3]/ul[1]/li[4]/span[1]", anchor: "LanguageSpokenTypesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LanguageSpokenTypesList_listbox > li.k-list-item.k-hover:nth-of-type(4) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[4]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ProviderMalpracticeinfogridId"] = {
      strategies: [
        { type: "css", value: "input#Provider_MalpracticeInfoGrid_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["Yes"] = {
      strategies: [
        { type: "id", value: "okButton" },
        { type: "data-dismiss", value: "modal" },
        { type: "role", value: "Yes", role: "radio" },
        { type: "label", value: "Yes" },
        { type: "name", value: "Provider.EnrollmentEDIInformation.ElectronicClaimsSubmissionParticipation.ElectronicClaimsSubmissionParticipationQuestion.ID" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"msgButtonRow\"]/div[1]/input[2]", anchor: "msgButtonRow" },
        { type: "xpath", value: "//*[@id=\"modalMessagePopup\"]/div[1]/div[2]/div[1]/input[2]", anchor: "modalMessagePopup" },
        { type: "css", value: "#okButton" },
        { type: "css", value: "input#okButton" },
        { type: "css", value: "#Provider_EnrollmentEDIInformation_ElectronicClaimsSubmissionParticipation_ElectronicClaimsSubmissionParticipationQuestion_IDYes" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[2]/div[1]/div[2]/div[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Print Preview"] = {
      strategies: [
        { type: "id", value: "MCBMenu.PrintPreview" },
        { type: "role", value: "Print Preview", role: "menuitem" },
        { type: "label", value: "Print Preview" },
        { type: "exact-text", value: "Print Preview" },
        { type: "text", value: "Print Preview" },
        { type: "xpath", value: "//*[@id=\"mcbMenu\"]/li[8]", anchor: "mcbMenu" },
        { type: "xpath", value: "//*[@id=\"mcbContentBar\"]/div[1]/ul[1]/li[8]", anchor: "mcbContentBar" },
        { type: "css", value: "#MCBMenu\\.PrintPreview" },
        { type: "css", value: "li.k-item.k-menu-item.k-hover" },
        { type: "css", value: "li#MCBMenu.PrintPreview" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[4]/div[1]/div[1]/ul[1]/li[8]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_hov_PrintPreview"] = {
      strategies: [
        { type: "css", value: "a#PrintPreview" },
      ],
      component: "none",
    };

    this.fieldStrategies["Select All"] = {
      strategies: [
        { type: "id", value: "_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "role", value: "Select All", role: "checkbox" },
        { type: "aria-label", value: "Select All" },
        { type: "aria-labelledby", value: "_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "label", value: "Select All" },
        { type: "name", value: "checkedNodes" },
        { type: "xpath", value: "//*[@id=\"EnrollmentTOCTreeView_tv_active\"]/span[1]/span[2]/input[1]", anchor: "EnrollmentTOCTreeView_tv_active" },
        { type: "xpath", value: "//*[@id=\"EnrollmentTOCTreeView\"]/ul[1]/li[1]/span[1]/span[2]/input[1]", anchor: "EnrollmentTOCTreeView" },
        { type: "css", value: "#_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "css", value: "input[name=\"checkedNodes\"]" },
        { type: "css", value: "input#_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[5]/div[1]/div[4]/div[1]/div[3]/div[2]/div[2]/div[2]/div[1]/div[1]/ul[1]/li[1]/span[1]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Print"] = {
      strategies: [
        { type: "id", value: "PrintPreviewBtn" },
        { type: "role", value: "Print", role: "button" },
        { type: "label", value: "Print" },
        { type: "exact-text", value: "Print" },
        { type: "text", value: "Print" },
        { type: "xpath", value: "//*[@id=\"pnlPrintPreviewBody\"]/div[3]/span[1]/button[1]", anchor: "pnlPrintPreviewBody" },
        { type: "xpath", value: "//*[@id=\"divPrintPreviewMCBPanel\"]/div[2]/div[3]/span[1]/button[1]", anchor: "divPrintPreviewMCBPanel" },
        { type: "css", value: "#PrintPreviewBtn" },
        { type: "css", value: "button.primary-button" },
        { type: "css", value: "button#PrintPreviewBtn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[5]/div[1]/div[4]/div[1]/div[3]/div[2]/div[3]/span[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_mnu_PrintPreview2"] = {
      strategies: [
        { type: "css", value: "getByRole('menuitem', { name: 'Print Preview' })" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_Enrollmentselfdisclosuregroups"] = {
      strategies: [
        { type: "css", value: "input#EnrollmentSelfDisclosureGroups[9]_EnrollmentSelfDisclosureGroupQuestions[0]_SelfDisclosureGroupQuestios_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups"] = {
      strategies: [
        { type: "css", value: "input#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_1__EnrollSelfDiscGeneralDetailsQuestionTwo_PhoneNumber_PhoneNumber" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption"] = {
      strategies: [
        { type: "css", value: "getByText('Texas')" },
      ],
      component: "none",
    };

    this.fieldStrategies["United States"] = {
      strategies: [
        { type: "label", value: "United States" },
        { type: "exact-text", value: "United States" },
        { type: "text", value: "United States" },
        { type: "xpath", value: "//*[@id=\"EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox\"]/li[1]/span[1]", anchor: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_1__EnrollSelfDiscGeneralDetailsQuestionTwo_Address_CountriesList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[14]/div[1]/div[1]/div[2]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption3"] = {
      strategies: [
        { type: "css", value: "getByText('Work')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption4"] = {
      strategies: [
        { type: "css", value: "getByText('Texas')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption5"] = {
      strategies: [
        { type: "css", value: "getByText('United States')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption6"] = {
      strategies: [
        { type: "css", value: "getByText('Work')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_Enrollselfdiscsubcontownership"] = {
      strategies: [
        { type: "css", value: "input#EnrollSelfDiscSubContOwnerShipDetailsQuestionTwo_SubcontacterQuestions_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_Individualownershipquestion1Id"] = {
      strategies: [
        { type: "css", value: "input#IndividualOwnershipQuestion1_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["Managing Employee"] = {
      strategies: [
        { type: "label", value: "Managing Employee" },
        { type: "exact-text", value: "Managing Employee" },
        { type: "text", value: "Managing Employee" },
        { type: "xpath", value: "//*[@id=\"RelationshipWithOrganizationList_listbox\"]/li[3]/span[1]", anchor: "RelationshipWithOrganizationList_listbox" },
        { type: "xpath", value: "//*[@id=\"RelationshipWithOrganizationList-list\"]/div[3]/ul[1]/li[3]/span[1]", anchor: "RelationshipWithOrganizationList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#RelationshipWithOrganizationList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Title"] = {
      strategies: [
        { type: "id", value: "FullName_Title" },
        { type: "data-val-length-max", value: "Title has a maximum length of 40 characters." },
        { type: "data-val-regex", value: "Title contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Title Title as it should appear on written communication.", role: "textbox" },
        { type: "aria-labelledby", value: "Title Title as it should appear on written communication." },
        { type: "label", value: "Title" },
        { type: "name", value: "FullName.Title" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Title_parent\"]/div[2]/span[1]/input[1]", anchor: "Title_parent" },
        { type: "xpath", value: "//*[@id=\"divManagingIndividualQuestionOne\"]/div[2]/div[2]/span[1]/input[1]", anchor: "divManagingIndividualQuestionOne" },
        { type: "css", value: "#FullName_Title" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"FullName.Title\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[2]/div[1]/div[1]/div[1]/form[1]/div[3]/div[1]/div[2]/div[3]/div[1]/fieldset[1]/div[1]/div[4]/div[2]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_FullnameLast"] = {
      strategies: [
        { type: "css", value: "input#FullName_Last" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_FullnameFirst"] = {
      strategies: [
        { type: "css", value: "input#FullName_First" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Ssncode"] = {
      strategies: [
        { type: "css", value: "input#SSNCode" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Birthdate"] = {
      strategies: [
        { type: "css", value: "input#Birthdate" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ManagingAddressLine1"] = {
      strategies: [
        { type: "css", value: "input#Managing_Address_Line1" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ManagingAddressCity"] = {
      strategies: [
        { type: "css", value: "input#Managing_Address_City" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ManagingAddressCityOption"] = {
      strategies: [
        { type: "css", value: "getByText('Texas')" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ManagingAddressPostalcode"] = {
      strategies: [
        { type: "css", value: "input#Managing_Address_PostalCode" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeetwoQuestionId"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeTwo_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeethreemodelQues"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeThreeModel_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeefourQuestionId"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeFour_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeefiveQuestionId"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeFive_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeesixQuestionId"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeSix_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeesevenQuestionI"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeSeven_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeeeightQuestionI"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeEight_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingemployeenineQuestionId"] = {
      strategies: [
        { type: "css", value: "input#ManagingEmployeeNine_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingindividualtenQuestionI"] = {
      strategies: [
        { type: "css", value: "input#ManagingIndividualTen_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingindividualelevenQuesti"] = {
      strategies: [
        { type: "css", value: "input#ManagingIndividualEleven_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingindividualtwelveQuesti"] = {
      strategies: [
        { type: "css", value: "input#ManagingIndividualTwelve_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ManagingindividualthirteenQues"] = {
      strategies: [
        { type: "css", value: "input#ManagingIndividualThirteen_Question_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_Enrollbusinesstransactiondetai"] = {
      strategies: [
        { type: "css", value: "input#EnrollBusinessTransactionDetails_BusinessTransactionQuestion_IDNo" },
      ],
      component: "none",
    };

    this.fieldStrategies["File Transfer"] = {
      strategies: [
        { type: "label", value: "File Transfer" },
        { type: "exact-text", value: "File Transfer" },
        { type: "text", value: "File Transfer" },
        { type: "xpath", value: "//*[@id=\"TransmissionMethodTypeList_listbox\"]/li[5]/span[1]", anchor: "TransmissionMethodTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"TransmissionMethodTypeList-list\"]/div[3]/ul[1]/li[5]/span[1]", anchor: "TransmissionMethodTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TransmissionMethodTypeList_listbox > li.k-list-item.k-hover:nth-of-type(5) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[5]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Federal W-9 Form"] = {
      strategies: [
        { type: "label", value: "Federal W-9 Form" },
        { type: "exact-text", value: "Federal W-9 Form" },
        { type: "text", value: "Federal W-9 Form" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[3]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[3]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[13]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Select Files..."] = {
      strategies: [
        { type: "id", value: "files" },
        { type: "data-role", value: "upload" },
        { type: "label", value: "Select Files..." },
        { type: "aria-label", value: "Select Files..." },
        { type: "aria-labelledby", value: "files" },
        { type: "name", value: "files" },
        { type: "exact-text", value: "Select Files..." },
        { type: "text", value: "Select Files..." },
        { type: "aria-hidden", value: "true" },
        { type: "xpath", value: "//*[@id=\"divUploadFile\"]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]", anchor: "divUploadFile" },
        { type: "xpath", value: "//*[@id=\"AttachmentEditForm\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[3]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]", anchor: "AttachmentEditForm" },
        { type: "css", value: "span.k-button-text" },
        { type: "css", value: "div.editor-field:nth-of-type(2) > div.k-upload.k-upload-async:nth-of-type(1) > div.k-dropzone.k-upload-dropzone > div.k-upload-button-wrap > div.k-button.k-upload-button > span.k-button-text" },
        { type: "css", value: "#files" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[3]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Files"] = {
      strategies: [
        { type: "css", value: "input#files" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_FilesOption"] = {
      strategies: [
        { type: "css", value: "getByText('File Transfer')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Physician\u2019s board certification: Evidence of current board certification by ABMS"] = {
      strategies: [
        { type: "label", value: "Physician\u2019s board certification: Evidence of current board certification by ABMS, AOA, ABOMS, ABPS, ABOPPM, RCPSG, CFPC or RCPCS" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[2]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[2]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_FilesOption2"] = {
      strategies: [
        { type: "css", value: "getByText('File Transfer')" },
      ],
      component: "none",
    };

    this.fieldStrategies["CSR Certificate"] = {
      strategies: [
        { type: "label", value: "CSR Certificate" },
        { type: "exact-text", value: "CSR Certificate" },
        { type: "text", value: "CSR Certificate" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_FilesOption3"] = {
      strategies: [
        { type: "css", value: "getByText('File Transfer')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Curriculum vitae: List current position and a continuous five-year work history,"] = {
      strategies: [
        { type: "label", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "exact-text", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "text", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[19]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_FilesOption4"] = {
      strategies: [
        { type: "css", value: "getByText('File Transfer')" },
      ],
      component: "none",
    };

    this.fieldStrategies["Liability Insurance Declaration Page"] = {
      strategies: [
        { type: "label", value: "Liability Insurance Declaration Page" },
        { type: "exact-text", value: "Liability Insurance Declaration Page" },
        { type: "text", value: "Liability Insurance Declaration Page" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[2]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[2]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_FilesOption5"] = {
      strategies: [
        { type: "css", value: "getByText('File Transfer')" },
      ],
      component: "none",
    };

    this.fieldStrategies["License"] = {
      strategies: [
        { type: "label", value: "License" },
        { type: "exact-text", value: "License" },
        { type: "text", value: "License" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[23]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["I Agree"] = {
      strategies: [
        { type: "id", value: "Provider_LstMCOConsent_0__IsMCOConsentSigned" },
        { type: "data-role", value: "checkbox" },
        { type: "data-val-length-max", value: "I Agree has a maximum length of 10 characters." },
        { type: "data-val-required", value: "I Agree is a required field." },
        { type: "role", value: "I Agree", role: "checkbox" },
        { type: "label", value: "I Agree" },
        { type: "name", value: "Provider.LstMCOConsent[0].IsMCOConsentSigned" },
        { type: "aria-describedby", value: "Provider_LstMCOConsent_0__IsMCOConsentSignedHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.LstMCOConsent[0].IsMCOConsentSigned_parent\"]/div[2]/span[2]/input[1]", anchor: "Provider.LstMCOConsent[0].IsMCOConsentSigned_parent" },
        { type: "xpath", value: "//*[@id=\"divMCOConsentFormContainer\"]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[1]/div[2]/span[2]/input[1]", anchor: "divMCOConsentFormContainer" },
        { type: "css", value: "#Provider_LstMCOConsent_0__IsMCOConsentSigned" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"Provider.LstMCOConsent[0].IsMCOConsentSigned\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[1]/div[2]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Middle Name"] = {
      strategies: [
        { type: "id", value: "Provider_LstMCOConsent_0__PersonName_Middle" },
        { type: "data-val-length-max", value: "Middle Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Middle Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Middle Name Enter the Middle Name. This field is optional.", role: "textbox" },
        { type: "aria-labelledby", value: "Middle Name Enter the Middle Name. This field is optional." },
        { type: "label", value: "Middle Name" },
        { type: "name", value: "Provider.LstMCOConsent[0].PersonName.Middle" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.LstMCOConsent[0].PersonName.Middle_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.LstMCOConsent[0].PersonName.Middle_parent" },
        { type: "xpath", value: "//*[@id=\"divMCOConsentFormContainer\"]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[2]/div[4]/div[2]/span[1]/input[1]", anchor: "divMCOConsentFormContainer" },
        { type: "css", value: "#Provider_LstMCOConsent_0__PersonName_Middle" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.LstMCOConsent[0].PersonName.Middle\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[2]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_mnu_PrintPreview3"] = {
      strategies: [
        { type: "css", value: "getByRole('menuitem', { name: 'Print Preview' })" },
      ],
      component: "none",
    };

    this.fieldStrategies["Proceed"] = {
      strategies: [
        { type: "id", value: "proceedButton" },
        { type: "role", value: "Proceed", role: "button" },
        { type: "aria-labelledby", value: "Proceed" },
        { type: "label", value: "Proceed" },
        { type: "title", value: "Proceed" },
        { type: "xpath", value: "//*[@id=\"divSubmit\"]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]", anchor: "divSubmit" },
        { type: "xpath", value: "//*[@id=\"step23\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]", anchor: "step23" },
        { type: "css", value: "#proceedButton" },
        { type: "css", value: "input.btn-spacer-right" },
        { type: "css", value: "input#proceedButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["I Accept"] = {
      strategies: [
        { type: "id", value: "Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAccept" },
        { type: "data-role", value: "checkbox" },
        { type: "data-val-required", value: "I Accept is a required field." },
        { type: "role", value: "I Accept", role: "checkbox" },
        { type: "label", value: "I Accept" },
        { type: "name", value: "Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept" },
        { type: "aria-describedby", value: "Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAcceptHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept_parent\"]/div[2]/span[2]/input[1]", anchor: "Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept_parent" },
        { type: "xpath", value: "//*[@id=\"agreementAccept\"]/div[1]/div[2]/span[2]/input[1]", anchor: "agreementAccept" },
        { type: "css", value: "#Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAccept" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[4]/div[1]/div[3]/div[1]/div[6]/div[1]/div[2]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_ProviderAgreementSignatureacce"] = {
      strategies: [
        { type: "css", value: "input#Provider_Agreement_SignatureAccept" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderAgreementTitle"] = {
      strategies: [
        { type: "css", value: "input#Provider_Agreement_Title" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderAgreementLast"] = {
      strategies: [
        { type: "css", value: "input#Provider_Agreement_Last" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderAgreementFirst"] = {
      strategies: [
        { type: "css", value: "input#Provider_Agreement_First" },
      ],
      component: "none",
    };

    this.fieldStrategies["Request Verification Code"] = {
      strategies: [
        { type: "id", value: "requestVerificationCodeButton" },
        { type: "role", value: "Request Verification Code", role: "button" },
        { type: "aria-labelledby", value: "Request Verification Code" },
        { type: "label", value: "Request Verification Code" },
        { type: "title", value: "Request Verification Code" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"signatureDiv\"]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]", anchor: "signatureDiv" },
        { type: "xpath", value: "//*[@id=\"divSubmit\"]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]", anchor: "divSubmit" },
        { type: "css", value: "#requestVerificationCodeButton" },
        { type: "css", value: "input#requestVerificationCodeButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Verification Code"] = {
      strategies: [
        { type: "id", value: "Provider_Agreement_VerificationCode" },
        { type: "data-val-length-max", value: "Verification Code has a maximum length of 8 characters." },
        { type: "data-val-regex", value: "Verification Code is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Verification Code Verification Code", role: "textbox" },
        { type: "aria-labelledby", value: "Verification Code Verification Code" },
        { type: "label", value: "Verification Code" },
        { type: "name", value: "Provider.Agreement.VerificationCode" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.Agreement.VerificationCode_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.Agreement.VerificationCode_parent" },
        { type: "xpath", value: "//*[@id=\"signatureDiv\"]/div[4]/div[1]/div[7]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]", anchor: "signatureDiv" },
        { type: "css", value: "#Provider_Agreement_VerificationCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.Agreement.VerificationCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Open PDF"] = {
      strategies: [
        { type: "id", value: "fallbackOpenButton" },
        { type: "data-l10n-id", value: "pdfjs-embed-fallback-open-button" },
        { type: "role", value: "Open PDF", role: "button" },
        { type: "label", value: "Open PDF" },
        { type: "exact-text", value: "Open PDF" },
        { type: "text", value: "Open PDF" },
        { type: "xpath", value: "//*[@id=\"fallbackContainer\"]/button[1]", anchor: "fallbackContainer" },
        { type: "css", value: "#fallbackOpenButton" },
        { type: "css", value: "button.primary" },
        { type: "css", value: "button#fallbackOpenButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Last Name"] = {
      strategies: [
        { type: "id", value: "Provider_ProviderName_PersonName_Last" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Last Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Last Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Last Name is a required field." },
        { type: "role", value: "Last Name Enter the Last Name.", role: "textbox" },
        { type: "aria-labelledby", value: "Last Name Enter the Last Name." },
        { type: "label", value: "Last Name" },
        { type: "name", value: "Provider.ProviderName.PersonName.Last" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PersonNameDiscGeneral.Last_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Provider.ProviderName.PersonName.Last_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.ProviderName.PersonName.Last_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameFirst\"]/div[2]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameFirst" },
        { type: "css", value: "#Provider_ProviderName_PersonName_Last" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.ProviderName.PersonName.Last\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Type Here to Search"] = {
      strategies: [
        { type: "data-appmap-search", value: "1" },
        { type: "role", value: "Type Here to Search", role: "searchbox" },
        { type: "label", value: "Type Here to Search" },
        { type: "aria-labelledby", value: "TaxonomyList" },
        { type: "placeholder", value: "Type Here to Search" },
        { type: "aria-haspopup", value: "listbox" },
        { type: "aria-autocomplete", value: "list" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-controls", value: "TaxonomyList_listbox" },
        { type: "aria-activedescendant", value: "77bbd2b0-6711-460f-bdb8-29e9ab9b901a" },
        { type: "aria-busy", value: "false" },
        { type: "xpath", value: "//*[@id=\"pubPrvEnrllPage\"]/div[17]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "pubPrvEnrllPage" },
        { type: "xpath", value: "//*[@id=\"pubPrvEnrllPage\"]/div[15]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "pubPrvEnrllPage" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "div.k-animation-container.k-animation-container-shown:nth-of-type(17) > div.k-child-animation-container > div.k-list-container.k-popup > div.k-list-filter:nth-of-type(1) > span.k-searchbox.k-input > input.k-input-inner" },
        { type: "css", value: "div.k-animation-container.k-animation-container-shown:nth-of-type(15) > div.k-child-animation-container > div.k-list-container.k-popup > div.k-list-filter:nth-of-type(1) > span.k-searchbox.k-input > input.k-input-inner" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Emergency Phone Number"] = {
      strategies: [
        { type: "id", value: "ServiceLocation_ServiceLocHoursAfter_PhoneNumber" },
        { type: "data-val-regex", value: "Enter Valid Phone Number." },
        { type: "data-val-regex-pattern", value: "^(?!(^\\(?(0{3})\\)?( |-|\\.)?0{3}( |-|\\.)?0{4}$))(^\\(?(\\d{3,3})\\)?( |-|\\.)?\\d{3,3}( |-|\\.)?\\d{4,4}$)" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "Emergency Phone Number is a required field." },
        { type: "role", value: "Emergency Phone Number Enter the phone number for after- hours service.", role: "textbox" },
        { type: "aria-labelledby", value: "Emergency Phone Number Enter the phone number for after- hours service." },
        { type: "label", value: "Emergency Phone Number" },
        { type: "name", value: "ServiceLocation.ServiceLocHoursAfter.PhoneNumber" },
        { type: "aria-placeholder", value: "000-000-0000" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation.ServiceLocHoursAfter.PhoneNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "ServiceLocation.ServiceLocHoursAfter.PhoneNumber_parent" },
        { type: "xpath", value: "//*[@id=\"serLocationAdd\"]/div[8]/div[2]/span[1]/input[1]", anchor: "serLocationAdd" },
        { type: "css", value: "#ServiceLocation_ServiceLocHoursAfter_PhoneNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ServiceLocation.ServiceLocHoursAfter.PhoneNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[18]/div[1]/div[4]/div[1]/div[1]/div[1]/div[8]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ZIP Code"] = {
      strategies: [
        { type: "id", value: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_PostalCode" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "ZIP Code has a maximum length of 10 characters." },
        { type: "data-val-regex", value: "ZIP Code contains invalid numbers. The value needs to be in the format nnnnn or nnnnn-nnnn." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)(?!00000)[0-9]{5}[- /]?([0-9]{4})?$" },
        { type: "data-val-required", value: "ZIP Code is a required field." },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "ZIP Code Enter ZIP Code.", role: "textbox" },
        { type: "aria-labelledby", value: "ZIP Code Enter ZIP Code." },
        { type: "label", value: "ZIP Code" },
        { type: "name", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[0].EnrollSelfDiscGeneralDetailsQuestionThree.Address.PostalCode" },
        { type: "aria-placeholder", value: "00000-0000" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.PostalCode_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Address.PostalCode_parent\"]/div[2]/span[1]/input[1]", anchor: "Address.PostalCode_parent" },
        { type: "xpath", value: "//*[@id=\"disclosure80\"]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]", anchor: "disclosure80" },
        { type: "css", value: "#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_PostalCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[0].EnrollSelfDiscGeneralDetailsQuestionThree.Address.PostalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[3]/div[1]/div[3]/fieldset[1]/div[3]/div[9]/div[1]/div[2]/div[1]/div[3]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Start"] = {
      strategies: [
        { type: "id", value: "nextButton" },
        { type: "role", value: "Start", role: "button" },
        { type: "aria-labelledby", value: "Start" },
        { type: "label", value: "Start" },
        { type: "xpath", value: "//*[@id=\"modelEditorButtonRow\"]/div[2]/input[3]", anchor: "modelEditorButtonRow" },
        { type: "xpath", value: "//*[@id=\"step1ButtonRow\"]/div[1]/div[2]/input[3]", anchor: "step1ButtonRow" },
        { type: "css", value: "#nextButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#nextButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[3]/div[1]/div[2]/input[3]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_EnrollmentcreatecredentialsEma"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_EmailAddress" },
        { type: "data-email-msg", value: "Email is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Email has a maximum length of 150 characters." },
        { type: "data-val-regex", value: "Email is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-regex-pattern", value: "^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*@([a-zA-Z0-9]+[\\w-]+\\.)+[a-zA-Z]{1}[a-zA-Z0-9-]{1,62}$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Email is a required field." },
        { type: "data-val-equalto-other", value: "Email addresses do not match." },
        { type: "role", value: "Email The Application Tracking Number will be sent to this address.", role: "textbox" },
        { type: "aria-labelledby", value: "Email The Application Tracking Number will be sent to this address." },
        { type: "label", value: "Email" },
        { type: "name", value: "EnrollmentCreateCredentials.EmailAddress" },
        { type: "exact-text", value: "Email" },
        { type: "text", value: "Email" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.EmailAddress_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.EmailAddress_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_EmailAddress" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.EmailAddress\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_EnrollmentcreatecredentialsPas"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_Password" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Password has a maximum length of 20 characters." },
        { type: "data-val-regex", value: "Password must be 8 to 20 characters in length, contain a minimum of 1 numeric digit, 1 uppercase letter and 1 lowercase letter. The characters ; * ^ : ~ < > % are not allowed." },
        { type: "data-val-regex-pattern", value: "^(?=.{8,20}$)(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])([^ ;*^:~<>%])*$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Password is a required field." },
        { type: "data-val-equalto-other", value: "Passwords do not match." },
        { type: "role", value: "Password Passwords must be between 8 and 20 characters and include a minimum of one upper case letter, one lower case letter and one numeric digit", role: "textbox" },
        { type: "aria-labelledby", value: "Password Passwords must be between 8 and 20 characters and include a minimum of one upper case letter, one lower case letter and one numeric digit" },
        { type: "label", value: "Password" },
        { type: "name", value: "EnrollmentCreateCredentials.Password" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.Password_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.Password_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[5]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_Password" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.Password\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_EnrollmentcreatecredentialsPro"] = {
      strategies: [
        { type: "id", value: "EnrollmentCreateCredentials_ProviderReference" },
        { type: "data-val-length-max", value: "Provider Reference has a maximum length of 100 characters." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Provider Reference Enter internal reference information to help you identify the enrollment, should not exceed 100 characters.", role: "textbox" },
        { type: "aria-labelledby", value: "Provider Reference Enter internal reference information to help you identify the enrollment, should not exceed 100 characters." },
        { type: "label", value: "Provider Reference" },
        { type: "name", value: "EnrollmentCreateCredentials.ProviderReference" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCreateCredentials.ProviderReference_parent\"]/div[2]/span[1]/input[1]", anchor: "EnrollmentCreateCredentials.ProviderReference_parent" },
        { type: "xpath", value: "//*[@id=\"step2\"]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[7]/div[2]/span[1]/input[1]", anchor: "step2" },
        { type: "css", value: "#EnrollmentCreateCredentials_ProviderReference" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentCreateCredentials.ProviderReference\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[7]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Register"] = {
      strategies: [
        { type: "id", value: "nextButton" },
        { type: "role", value: "Start", role: "button" },
        { type: "aria-labelledby", value: "Start" },
        { type: "label", value: "Start" },
        { type: "xpath", value: "//*[@id=\"modelEditorButtonRow\"]/div[2]/input[3]", anchor: "modelEditorButtonRow" },
        { type: "xpath", value: "//*[@id=\"step2ButtonRow\"]/div[1]/div[2]/input[3]", anchor: "step2ButtonRow" },
        { type: "css", value: "#nextButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#nextButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/div[2]/input[3]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Okbutton"] = {
      strategies: [
        { type: "id", value: "okButton" },
        { type: "data-dismiss", value: "modal" },
        { type: "xpath", value: "//*[@id=\"msgButtonRow\"]/div[1]/input[1]", anchor: "msgButtonRow" },
        { type: "xpath", value: "//*[@id=\"modalMessagePopup\"]/div[1]/div[2]/div[1]/input[1]", anchor: "modalMessagePopup" },
        { type: "css", value: "#okButton" },
        { type: "css", value: "input#okButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[30]/div[2]/div[1]/div[2]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentcreatecredOption"] = {
      strategies: [
        { type: "label", value: "Individual" },
        { type: "exact-text", value: "Individual" },
        { type: "text", value: "Individual" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_EnrollmentTypeList_listbox\"]/li[1]/span[1]", anchor: "EnrollmentCriteria_EnrollmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_EnrollmentTypeList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "EnrollmentCriteria_EnrollmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentCriteria_EnrollmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#Provider_OrganizationStructure_OrganizationTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentcreatecredOption2"] = {
      strategies: [
        { type: "label", value: "Physician" },
        { type: "exact-text", value: "Physician" },
        { type: "text", value: "Physician" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_ProviderTypeList_listbox\"]/li[21]/span[1]", anchor: "EnrollmentCriteria_ProviderTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentCriteria_ProviderTypeList-list\"]/div[3]/ul[1]/li[21]/span[1]", anchor: "EnrollmentCriteria_ProviderTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentCriteria_ProviderTypeList_listbox > li.k-list-item.k-hover:nth-of-type(21) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[2]/div[3]/ul[1]/li[21]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentcreatecredOption3"] = {
      strategies: [
        { type: "label", value: "AddressMCE" },
        { type: "exact-text", value: "AddressMCE" },
        { type: "text", value: "AddressMCE" },
        { type: "xpath", value: "//*[@id=\"b8f44ab9-32d2-495e-bf27-809da682d372\"]/span[1]", anchor: "b8f44ab9-32d2-495e-bf27-809da682d372" },
        { type: "xpath", value: "//*[@id=\"mcoPrograms_listbox\"]/li[1]/span[1]", anchor: "mcoPrograms_listbox" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "li#b8f44ab9-32d2-495e-bf27-809da682d372 > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[28]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderProvidernamePersonname"] = {
      strategies: [
        { type: "id", value: "Provider_ProviderName_PersonName_First" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "First Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "First Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "First Name is a required field." },
        { type: "role", value: "First Name Enter the First Name.", role: "textbox" },
        { type: "aria-labelledby", value: "First Name Enter the First Name." },
        { type: "label", value: "First Name" },
        { type: "name", value: "Provider.ProviderName.PersonName.First" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PersonNameDiscGeneral.First_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Provider.ProviderName.PersonName.First_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.ProviderName.PersonName.First_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameFirst\"]/div[3]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameFirst" },
        { type: "css", value: "#Provider_ProviderName_PersonName_First" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.ProviderName.PersonName.First\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderIndividualproviderBirt"] = {
      strategies: [
        { type: "id", value: "Provider_IndividualProvider_BirthDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "Birth Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-length-max", value: "Birth Date has a maximum length of 10 characters." },
        { type: "data-val-minmax-date", value: "Birth Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-role", value: "datepicker" },
        { type: "data-val-required", value: "Birth Date is a required field." },
        { type: "role", value: "Birth Date Enter the Date of Birth", role: "combobox" },
        { type: "aria-labelledby", value: "Birth Date Enter the Date of Birth" },
        { type: "label", value: "Birth Date" },
        { type: "name", value: "Provider.IndividualProvider.BirthDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "Provider_IndividualProvider_BirthDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.IndividualProvider.BirthDate_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.IndividualProvider.BirthDate_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameSecond\"]/div[1]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameSecond" },
        { type: "css", value: "#Provider_IndividualProvider_BirthDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.IndividualProvider.BirthDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[5]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderNationalprovideridenti"] = {
      strategies: [
        { type: "id", value: "Provider_NationalProviderIdentifier" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "Enter Valid NPI." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "NPI is a required field." },
        { type: "role", value: "NPI Enter the ten digit National Provider Identifier as printed on the NPPES letter.", role: "textbox" },
        { type: "aria-labelledby", value: "NPI Enter the ten digit National Provider Identifier as printed on the NPPES letter." },
        { type: "label", value: "NPI" },
        { type: "name", value: "Provider.NationalProviderIdentifier" },
        { type: "aria-placeholder", value: "0000000000" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.NationalProviderIdentifier_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.NationalProviderIdentifier_parent" },
        { type: "xpath", value: "//*[@id=\"divNPI\"]/div[1]/div[2]/span[1]/input[1]", anchor: "divNPI" },
        { type: "css", value: "#Provider_NationalProviderIdentifier" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.NationalProviderIdentifier\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[7]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderTaxidentificationSsn"] = {
      strategies: [
        { type: "id", value: "Provider_TaxIdentification_SSN" },
        { type: "data-val", value: "true" },
        { type: "data-val-redact-regex", value: "Enter a valid SSN." },
        { type: "data-val-regex-pattern", value: "^(.)*$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-widget-type", value: "SSNWithRedact" },
        { type: "data-val-required", value: "SSN is a required field." },
        { type: "role", value: "SSN Enter the Social Security Number.", role: "textbox" },
        { type: "aria-labelledby", value: "SSN Enter the Social Security Number." },
        { type: "label", value: "SSN" },
        { type: "name", value: "Provider.TaxIdentification.SSN" },
        { type: "aria-placeholder", value: "&&&-&&-&&&&" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.TaxIdentification.SSN_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.TaxIdentification.SSN_parent" },
        { type: "xpath", value: "//*[@id=\"divProviderSSNCode\"]/div[1]/div[2]/span[1]/input[1]", anchor: "divProviderSSNCode" },
        { type: "css", value: "#Provider_TaxIdentification_SSN" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.TaxIdentification.SSN\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[11]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ProviderTaxidentificOption"] = {
      strategies: [
        { type: "label", value: "English" },
        { type: "exact-text", value: "English" },
        { type: "text", value: "English" },
        { type: "xpath", value: "//*[@id=\"Provider_PreferredCommunicationDetails_LanguageListList_listbox\"]/li[1]/span[1]", anchor: "Provider_PreferredCommunicationDetails_LanguageListList_listbox" },
        { type: "xpath", value: "//*[@id=\"Provider_PreferredCommunicationDetails_LanguageListList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "Provider_PreferredCommunicationDetails_LanguageListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Provider_PreferredCommunicationDetails_LanguageListList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[19]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactAddressLine1"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_Line1" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Address Line 1 has a maximum length of 70 characters." },
        { type: "data-val-regex", value: "Address Line 1 contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Address Line 1 is a required field." },
        { type: "role", value: "Address Line 1 Enter the street Address.", role: "textbox" },
        { type: "aria-labelledby", value: "Address Line 1 Enter the street Address." },
        { type: "label", value: "Address Line 1" },
        { type: "name", value: "ApplicantContact.Address.Line1" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.Line1_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.Line1_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.Line1_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[7]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_Line1" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.Line1\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[7]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactAddressCity"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_City" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "City  has a maximum length of 70 characters." },
        { type: "data-val-regex", value: "City  contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "City  is a required field." },
        { type: "role", value: "City Enter the City name.", role: "textbox" },
        { type: "aria-labelledby", value: "City Enter the City name." },
        { type: "label", value: "City" },
        { type: "name", value: "ApplicantContact.Address.City" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.City_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.City_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.City_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[9]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_City" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.City\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[9]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ApplicantcontactAddrOption"] = {
      strategies: [
        { type: "label", value: "District of Columbia" },
        { type: "exact-text", value: "District of Columbia" },
        { type: "text", value: "District of Columbia" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_Address_StatesList_listbox\"]/li[10]/span[1]", anchor: "ApplicantContact_Address_StatesList_listbox" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_Address_StatesList-list\"]/div[3]/ul[1]/li[10]/span[1]", anchor: "ApplicantContact_Address_StatesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ApplicantContact_Address_StatesList_listbox > li.k-list-item.k-hover:nth-of-type(10) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[10]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactAddressPostalc"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_Address_PostalCode" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "ZIP Code/ Postal Code contains invalid numbers. The value needs to be in the format nnnnn or nnnnn-nnnn." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)(?!00000)[0-9]{5}[- /]?([0-9]{4})?$" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "ZIP Code/ Postal Code is a required field." },
        { type: "role", value: "ZIP Code/ Postal Code Enter Zip Code / Postal Code", role: "textbox" },
        { type: "aria-labelledby", value: "ZIP Code/ Postal Code Enter Zip Code / Postal Code" },
        { type: "label", value: "ZIP Code/ Postal Code" },
        { type: "name", value: "ApplicantContact.Address.PostalCode" },
        { type: "aria-placeholder", value: "00000-0000" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.Address.PostalCode_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.Address.PostalCode_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[12]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_Address_PostalCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.Address.PostalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[12]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ApplicantcontactAddrOption2"] = {
      strategies: [
        { type: "label", value: "Work" },
        { type: "exact-text", value: "Work" },
        { type: "text", value: "Work" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_PhoneNumberTypeList_listbox\"]/li[7]/span[1]", anchor: "ApplicantContact_PhoneNumberTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact_PhoneNumberTypeList-list\"]/div[3]/ul[1]/li[7]/span[1]", anchor: "ApplicantContact_PhoneNumberTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ApplicantContact_PhoneNumberTypeList_listbox > li.k-list-item.k-hover:nth-of-type(7) > span.k-list-item-text" },
        { type: "css", value: "ul#PhoneTypeList_listbox > li.k-list-item.k-hover:nth-of-type(7) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[23]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[7]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactPhonenumberPho"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_PhoneNumber_PhoneNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-regex", value: "Enter Valid Phone Number." },
        { type: "data-val-regex-pattern", value: "^(?!(^\\(?(0{3})\\)?( |-|\\.)?0{3}( |-|\\.)?0{4}$))(^\\(?(\\d{3,3})\\)?( |-|\\.)?\\d{3,3}( |-|\\.)?\\d{4,4}$)" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "Phone Number is a required field." },
        { type: "role", value: "Phone Number Enter Telephone Number including area code", role: "textbox" },
        { type: "aria-labelledby", value: "Phone Number Enter Telephone Number including area code" },
        { type: "label", value: "Phone Number" },
        { type: "name", value: "ApplicantContact.PhoneNumber.PhoneNumber" },
        { type: "aria-placeholder", value: "000-000-0000" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PhoneNumber.PhoneNumber_validationMessage" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.PhoneNumber.PhoneNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.PhoneNumber.PhoneNumber_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[14]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_PhoneNumber_PhoneNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.PhoneNumber.PhoneNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[14]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ApplicantcontactEmailaddress"] = {
      strategies: [
        { type: "id", value: "ApplicantContact_EmailAddress" },
        { type: "data-email-msg", value: "Email Address is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-length-max", value: "Email Address has a maximum length of 150 characters." },
        { type: "data-val-regex", value: "Email Address is not a valid email address. Enter email with 'name@domain' format." },
        { type: "data-val-regex-pattern", value: "^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*@([a-zA-Z0-9]+[\\w-]+\\.)+[a-zA-Z]{1}[a-zA-Z0-9-]{1,62}$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val", value: "true" },
        { type: "data-val-required", value: "Email Address is a required field." },
        { type: "role", value: "Email Address Enter the primary Email Address.", role: "textbox" },
        { type: "aria-labelledby", value: "Email Address Enter the primary Email Address." },
        { type: "label", value: "Email Address" },
        { type: "name", value: "ApplicantContact.EmailAddress" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"ApplicantContact.EmailAddress_parent\"]/div[2]/span[1]/input[1]", anchor: "ApplicantContact.EmailAddress_parent" },
        { type: "xpath", value: "//*[@id=\"divContactInformation\"]/div[3]/div[1]/div[18]/div[2]/span[1]/input[1]", anchor: "divContactInformation" },
        { type: "css", value: "#ApplicantContact_EmailAddress" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ApplicantContact.EmailAddress\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[18]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_SaveAndContinue"] = {
      strategies: [
        { type: "id", value: "tocBtnNext" },
        { type: "role", value: "Save and Continue", role: "button" },
        { type: "aria-labelledby", value: "Save and Continue" },
        { type: "label", value: "Save and Continue" },
        { type: "xpath", value: "//*[@id=\"tocButtonRow\"]/div[2]/input[2]", anchor: "tocButtonRow" },
        { type: "xpath", value: "//*[@id=\"toc\"]/div[2]/div[5]/div[1]/div[2]/input[2]", anchor: "toc" },
        { type: "css", value: "#tocBtnNext" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "input#tocBtnNext" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[2]/div[5]/div[1]/div[2]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_AddNewSpecialty"] = {
      strategies: [
        { type: "data-card-role", value: "cardaddbutton" },
        { type: "label", value: "Add New Specialty" },
        { type: "exact-text", value: "Add New Specialty" },
        { type: "text", value: "Add New Specialty" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId\"]/input[9]", anchor: "SpecailtyCardsId" },
        { type: "xpath", value: "//*[@id=\"divSpecialties\"]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/input[9]", anchor: "divSpecialties" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "div#SpecailtyCardsId > input.k-button.primary-button:nth-of-type(9)" },
        { type: "css", value: "a.card-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/input[9]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_SelectAValue"] = {
      strategies: [
        { type: "role", value: "State Select the State name.", role: "combobox" },
        { type: "label", value: "select a value..." },
        { type: "aria-labelledby", value: "State Select the State name." },
        { type: "exact-text", value: "select a value..." },
        { type: "text", value: "select a value..." },
        { type: "aria-expanded", value: "false" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-controls", value: "Address_StatesList_listbox" },
        { type: "aria-busy", value: "false" },
        { type: "aria-describedby", value: "bf497762-f2ee-46b1-b3d2-9fe22c622c08" },
        { type: "aria-activedescendant", value: "0736f8f4-5c74-439d-b9cb-444fd9b78677" },
        { type: "xpath", value: "//*[@id=\"260f4ed4-8d73-4a51-b557-389897efd886\"]/span[1]", anchor: "260f4ed4-8d73-4a51-b557-389897efd886" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_parent\"]/div[2]/span[1]/span[1]/span[1]", anchor: "SpecialtyCodeListList_parent" },
        { type: "css", value: "span.k-input-value-text" },
        { type: "css", value: "span#260f4ed4-8d73-4a51-b557-389897efd886 > span.k-input-value-text" },
        { type: "css", value: "span#44a6290e-6fa7-4f7a-9741-4149c4ad1b94 > span.k-input-value-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[2]/span[1]/span[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_Isprimary"] = {
      strategies: [
        { type: "id", value: "IsPrimary" },
        { type: "data-role", value: "checkbox" },
        { type: "role", value: "Make Primary", role: "checkbox" },
        { type: "label", value: "Make Primary" },
        { type: "name", value: "IsPrimary" },
        { type: "aria-describedby", value: "IsPrimaryHelpDesc" },
        { type: "xpath", value: "//*[@id=\"IsPrimary_parent\"]/div[2]/span[1]/input[1]", anchor: "IsPrimary_parent" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[1]/div[2]/span[1]/input[1]", anchor: "ViewSpecialityForm" },
        { type: "css", value: "#IsPrimary" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"IsPrimary\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ApplicantcontactEmaiOption2"] = {
      strategies: [
        { type: "label", value: "316-Family Practitioner" },
        { type: "exact-text", value: "316-Family Practitioner" },
        { type: "text", value: "316-Family Practitioner" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_listbox\"]/li[8]/span[1]", anchor: "SpecialtyCodeListList_listbox" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList-list\"]/div[3]/ul[1]/li[8]/span[1]", anchor: "SpecialtyCodeListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#SpecialtyCodeListList_listbox > li.k-list-item.k-hover:nth-of-type(8) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[8]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Effectivedate"] = {
      strategies: [
        { type: "id", value: "EffectiveDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "Effective Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-length-max", value: "Effective Date has a maximum length of 10 characters." },
        { type: "data-val-minmax-date", value: "Effective Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-val-required", value: "Effective Date is a required field." },
        { type: "data-role", value: "datepicker" },
        { type: "role", value: "Effective Date Enter the date on which the specialty designation began.", role: "combobox" },
        { type: "aria-labelledby", value: "Effective Date Enter the date on which the specialty designation began." },
        { type: "label", value: "Effective Date" },
        { type: "name", value: "EffectiveDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "EffectiveDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "xpath", value: "//*[@id=\"EffectiveDate_parent\"]/div[2]/span[1]/input[1]", anchor: "EffectiveDate_parent" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[4]/div[2]/span[1]/input[1]", anchor: "ViewSpecialityForm" },
        { type: "css", value: "#EffectiveDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EffectiveDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Save"] = {
      strategies: [
        { type: "id", value: "ViewSpecialityFormSaveButton" },
        { type: "role", value: "Save", role: "button" },
        { type: "aria-labelledby", value: "Save" },
        { type: "label", value: "Save" },
        { type: "xpath", value: "//*[@id=\"ViewSpecialityFormButtonRow\"]/span[1]/input[2]", anchor: "ViewSpecialityFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"SpecialityButtonSection\"]/div[1]/span[1]/input[2]", anchor: "SpecialityButtonSection" },
        { type: "css", value: "#ViewSpecialityFormSaveButton" },
        { type: "css", value: "input.btn-spacer-left.primary-button" },
        { type: "css", value: "input#ViewSpecialityFormSaveButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[5]/div[1]/span[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption"] = {
      strategies: [
        { type: "label", value: "207Q00000X - Family Medicine Physician" },
        { type: "exact-text", value: "207Q00000X - Family Medicine Physician" },
        { type: "text", value: "207Q00000X - Family Medicine Physician" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption2"] = {
      strategies: [
        { type: "label", value: "310-Allergist" },
        { type: "exact-text", value: "310-Allergist" },
        { type: "text", value: "310-Allergist" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList_listbox\"]/li[2]/span[1]", anchor: "SpecialtyCodeListList_listbox" },
        { type: "xpath", value: "//*[@id=\"SpecialtyCodeListList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "SpecialtyCodeListList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#SpecialtyCodeListList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption"] = {
      strategies: [
        { type: "label", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "exact-text", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "text", value: "207K00000X - Allergy & Immunology Physician" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_CreateNew"] = {
      strategies: [
        { type: "id", value: "taxonomyGridAddButton" },
        { type: "data-role", value: "button" },
        { type: "role", value: "Create New", role: "button" },
        { type: "label", value: "Create New" },
        { type: "exact-text", value: "Create New" },
        { type: "text", value: "Create New" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"taxonomyGrid\"]/div[1]/div[1]/button[1]", anchor: "taxonomyGrid" },
        { type: "xpath", value: "//*[@id=\"divSpecialities\"]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[1]/div[1]/button[1]", anchor: "divSpecialities" },
        { type: "css", value: "#taxonomyGridAddButton" },
        { type: "css", value: "button.k-focus" },
        { type: "css", value: "button#taxonomyGridAddButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption4"] = {
      strategies: [
        { type: "label", value: "101YP1600X - Pastoral Counselor" },
        { type: "exact-text", value: "101YP1600X - Pastoral Counselor" },
        { type: "text", value: "101YP1600X - Pastoral Counselor" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList_listbox\"]/li[1]/span[1]", anchor: "TaxonomyList_listbox" },
        { type: "xpath", value: "//*[@id=\"TaxonomyList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "TaxonomyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TaxonomyList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_DeleteCard"] = {
      strategies: [
        { type: "data-role", value: "tooltip" },
        { type: "role", value: "Delete Card", role: "button" },
        { type: "aria-label", value: "Delete Card" },
        { type: "label", value: "Delete Card" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId3\"]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]", anchor: "SpecailtyCardsId3" },
        { type: "xpath", value: "//*[@id=\"SpecailtyCardsId\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]", anchor: "SpecailtyCardsId" },
        { type: "css", value: "span.fa-solid.fa-trash-can.card-title-tools-icon-spacer" },
        { type: "css", value: "div.card-container-frame:nth-of-type(1) > div.card-container > div.card-detail > div.row.display-flex:nth-of-type(1) > div.card-title-tools:nth-of-type(2) > span.fa-solid.fa-trash-can:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[3]/div[1]/div[6]/div[1]/div[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/span[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Edit"] = {
      strategies: [
        { type: "id", value: "edit-btn" },
        { type: "role", value: "Edit", role: "button" },
        { type: "aria-label", value: "Edit" },
        { type: "label", value: "Edit" },
        { type: "xpath", value: "//*[@id=\"taxonomyGrid_active_cell\"]/div[1]/button[1]", anchor: "taxonomyGrid_active_cell" },
        { type: "xpath", value: "//*[@id=\"caf79827-b99b-4a6d-80c3-27fc7be32e96\"]/tr[2]/td[4]/div[1]/button[1]", anchor: "caf79827-b99b-4a6d-80c3-27fc7be32e96" },
        { type: "css", value: "button.k-grid-Edit.fa-solid.fa-square-pen" },
        { type: "css", value: "td#taxonomyGrid_active_cell > div > button.k-grid-Edit.fa-solid" },
        { type: "css", value: "#edit-btn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[3]/div[1]/div[2]/div[3]/div[1]/table[1]/tbody[1]/tr[2]/td[4]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Delete"] = {
      strategies: [
        { type: "id", value: "TaxonomyDeleteButton" },
        { type: "xpath", value: "//*[@id=\"TaxonomyEditFormButtonRow\"]/input[1]", anchor: "TaxonomyEditFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"taxonomyEditButtons\"]/div[1]/input[1]", anchor: "taxonomyEditButtons" },
        { type: "css", value: "#TaxonomyDeleteButton" },
        { type: "css", value: "input.cancel.btn-spacer-right" },
        { type: "css", value: "input#TaxonomyDeleteButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[2]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_LocationidentityName"] = {
      strategies: [
        { type: "id", value: "LocationIdentity_Name" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Location Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Location Name contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-val-required", value: "Location Name is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Location Name Enter the Service Location name.", role: "textbox" },
        { type: "aria-labelledby", value: "Location Name Enter the Service Location name." },
        { type: "label", value: "Location Name" },
        { type: "name", value: "LocationIdentity.Name" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"LocationIdentity.Name_parent\"]/div[2]/span[1]/input[1]", anchor: "LocationIdentity.Name_parent" },
        { type: "xpath", value: "//*[@id=\"serviceLocationAddressForm\"]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[3]/div[2]/span[1]/input[1]", anchor: "serviceLocationAddressForm" },
        { type: "css", value: "#LocationIdentity_Name" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LocationIdentity.Name\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressCityOption"] = {
      strategies: [
        { type: "label", value: "Texas" },
        { type: "exact-text", value: "Texas" },
        { type: "text", value: "Texas" },
        { type: "xpath", value: "//*[@id=\"Address_StatesList_listbox\"]/li[48]/span[1]", anchor: "Address_StatesList_listbox" },
        { type: "xpath", value: "//*[@id=\"Address_StatesList-list\"]/div[3]/ul[1]/li[48]/span[1]", anchor: "Address_StatesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Address_StatesList_listbox > li.k-list-item.k-hover:nth-of-type(48) > span.k-list-item-text" },
        { type: "css", value: "ul#StateList_listbox > li.k-list-item.k-hover:nth-of-type(48) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[48]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressPostalcodeOption"] = {
      strategies: [
        { type: "label", value: "Travis" },
        { type: "exact-text", value: "Travis" },
        { type: "text", value: "Travis" },
        { type: "xpath", value: "//*[@id=\"Address_CountyList_listbox\"]/li[227]/span[1]", anchor: "Address_CountyList_listbox" },
        { type: "xpath", value: "//*[@id=\"Address_CountyList-list\"]/div[3]/ul[1]/li[227]/span[1]", anchor: "Address_CountyList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Address_CountyList_listbox > li.k-list-item.k-hover:nth-of-type(227) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[227]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ServicelocationServicelochours"] = {
      strategies: [
        { type: "id", value: "ServiceLocation_ServiceLocHoursAfter_HoursAfterAnswer" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "What are your after-hour arrangements? has a maximum length of 200 characters." },
        { type: "data-val-regex", value: "What are your after-hour arrangements? contains invalid characters. The characters ; * ^ : ~ < > % and Unicode are not allowed." },
        { type: "data-val-regex-pattern", value: "^[A-Za-z0-9 `!@#$&()_+\\-={}|[\\]\\\"',.\\/?]+$" },
        { type: "data-val-required", value: "What are your after-hour arrangements? is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "What are your after-hour arrangements? Enter your after-hour arrangements", role: "textbox" },
        { type: "aria-labelledby", value: "What are your after-hour arrangements? Enter your after-hour arrangements" },
        { type: "label", value: "What are your after-hour arrangements?" },
        { type: "name", value: "ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer_parent\"]/div[2]/span[1]/input[1]", anchor: "ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer_parent" },
        { type: "xpath", value: "//*[@id=\"serLocationAdd\"]/div[6]/div[2]/span[1]/input[1]", anchor: "serLocationAdd" },
        { type: "css", value: "#ServiceLocation_ServiceLocHoursAfter_HoursAfterAnswer" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ServiceLocation.ServiceLocHoursAfter.HoursAfterAnswer\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[18]/div[1]/div[4]/div[1]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_PhonenumberPhoneextension"] = {
      strategies: [
        { type: "id", value: "PhoneNumber_PhoneExtension" },
        { type: "data-val-length-max", value: "Phone Extension has a maximum length of 5 characters." },
        { type: "data-val-regex", value: "Enter Valid Phone Extension Number" },
        { type: "data-val-regex-pattern", value: "^(?!(^0{0,5}$))(^[0-9]{1,5}$)" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Phone Extension Enter a Telephone Number Extension, if required", role: "textbox" },
        { type: "aria-labelledby", value: "Phone Extension Enter a Telephone Number Extension, if required" },
        { type: "label", value: "Phone Extension" },
        { type: "name", value: "PhoneNumber.PhoneExtension" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"PhoneNumber.PhoneExtension_parent\"]/div[2]/span[1]/input[1]", anchor: "PhoneNumber.PhoneExtension_parent" },
        { type: "xpath", value: "//*[@id=\"ServiceLocationPhoneNumbersEditForm\"]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "ServiceLocationPhoneNumbersEditForm" },
        { type: "css", value: "#PhoneNumber_PhoneExtension" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"PhoneNumber.PhoneExtension\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[3]/form[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option"] = {
      strategies: [
        { type: "label", value: "Monday" },
        { type: "exact-text", value: "Monday" },
        { type: "text", value: "Monday" },
        { type: "xpath", value: "//*[@id=\"DayList_listbox\"]/li[2]/span[1]", anchor: "DayList_listbox" },
        { type: "xpath", value: "//*[@id=\"DayList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "DayList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#DayList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[20]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option2"] = {
      strategies: [
        { type: "label", value: "09:00 AM" },
        { type: "exact-text", value: "09:00 AM" },
        { type: "text", value: "09:00 AM" },
        { type: "xpath", value: "//*[@id=\"FromHoursList_listbox\"]/li[38]/span[1]", anchor: "FromHoursList_listbox" },
        { type: "xpath", value: "//*[@id=\"FromHoursList-list\"]/div[3]/ul[1]/li[38]/span[1]", anchor: "FromHoursList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#FromHoursList_listbox > li.k-list-item.k-hover:nth-of-type(38) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[38]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option3"] = {
      strategies: [
        { type: "label", value: "09:45 AM" },
        { type: "exact-text", value: "09:45 AM" },
        { type: "text", value: "09:45 AM" },
        { type: "xpath", value: "//*[@id=\"ToHoursList_listbox\"]/li[40]/span[1]", anchor: "ToHoursList_listbox" },
        { type: "xpath", value: "//*[@id=\"ToHoursList-list\"]/div[3]/ul[1]/li[40]/span[1]", anchor: "ToHoursList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ToHoursList_listbox > li.k-list-item.k-hover:nth-of-type(40) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[22]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[40]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ServicelocationServiOption2"] = {
      strategies: [
        { type: "label", value: "Accepting new patients" },
        { type: "exact-text", value: "Accepting new patients" },
        { type: "text", value: "Accepting new patients" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox\"]/li[2]/span[1]", anchor: "ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList-list\"]/div[3]/ul[1]/li[2]/span[1]", anchor: "ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ServiceLocation_ServiceLocInformation_AcceptingNewPatientsList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ServicelocationServiOption3"] = {
      strategies: [
        { type: "label", value: "No Restrictions" },
        { type: "exact-text", value: "No Restrictions" },
        { type: "text", value: "No Restrictions" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox\"]/li[3]/span[1]", anchor: "ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation_ServiceLocationPreferedGender_GenderList-list\"]/div[3]/ul[1]/li[3]/span[1]", anchor: "ServiceLocation_ServiceLocationPreferedGender_GenderList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#ServiceLocation_ServiceLocationPreferedGender_GenderList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Cancel"] = {
      strategies: [
        { type: "id", value: "CancelAndResetButton" },
        { type: "role", value: "Cancel", role: "button" },
        { type: "aria-labelledby", value: "Cancel" },
        { type: "label", value: "Cancel" },
        { type: "xpath", value: "//*[@id=\"AddressSearchFormButtonRow\"]/input[1]", anchor: "AddressSearchFormButtonRow" },
        { type: "xpath", value: "//*[@id=\"SuggestedAddressButtonSection\"]/div[1]/input[1]", anchor: "SuggestedAddressButtonSection" },
        { type: "css", value: "#CancelAndResetButton" },
        { type: "css", value: "input.cancel.btn-spacer-right" },
        { type: "css", value: "input#CancelAndResetButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[18]/div[2]/div[1]/div[1]/div[6]/form[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[3]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_LocationpaytoLocationmodelAddr"] = {
      strategies: [
        { type: "id", value: "LocationPayTo_LocationModel_Address_CopyAddressInPayTo" },
        { type: "data-role", value: "checkbox" },
        { type: "role", value: "Same as Service Location", role: "checkbox" },
        { type: "label", value: "Same as Service Location" },
        { type: "name", value: "LocationPayTo.LocationModel.Address.CopyAddressInPayTo" },
        { type: "aria-describedby", value: "LocationPayTo_LocationModel_Address_CopyAddressInPayToHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"LocationModel.Address.CopyAddressInPayTo_parent\"]/div[2]/span[1]/input[1]", anchor: "LocationModel.Address.CopyAddressInPayTo_parent" },
        { type: "xpath", value: "//*[@id=\"divAddresssPayToPersonInfo\"]/div[2]/div[2]/span[1]/input[1]", anchor: "divAddresssPayToPersonInfo" },
        { type: "css", value: "#LocationPayTo_LocationModel_Address_CopyAddressInPayTo" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"LocationPayTo.LocationModel.Address.CopyAddressInPayTo\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_AddressLine1Option5"] = {
      strategies: [
        { type: "label", value: "Service Location" },
        { type: "exact-text", value: "Service Location" },
        { type: "text", value: "Service Location" },
        { type: "xpath", value: "//*[@id=\"LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox\"]/li[1]/span[1]", anchor: "LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox" },
        { type: "xpath", value: "//*[@id=\"LocationMailTo_LocationModel_Address_AddressCopiedFromList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "LocationMailTo_LocationModel_Address_AddressCopiedFromList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LocationMailTo_LocationModel_Address_AddressCopiedFromList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#LocationMailTo_LocationModel_ContactInformationCopiedFromList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[18]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Maximummedicaidmembercount"] = {
      strategies: [
        { type: "id", value: "MaximumMedicaidMemberCount" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Maximum Medicaid Member Count has a maximum length of 7 characters." },
        { type: "data-val-number", value: "Maximum Medicaid Member Count is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Maximum Medicaid Member Count is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Maximum Medicaid Member Count is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Maximum Medicaid Member Count Maximum Medicaid Member Count", role: "textbox" },
        { type: "aria-labelledby", value: "Maximum Medicaid Member Count Maximum Medicaid Member Count" },
        { type: "label", value: "Maximum Medicaid Member Count" },
        { type: "name", value: "MaximumMedicaidMemberCount" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"MaximumMedicaidMemberCount_parent\"]/div[2]/span[1]/input[1]", anchor: "MaximumMedicaidMemberCount_parent" },
        { type: "xpath", value: "//*[@id=\"ViewCapacityForm\"]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "ViewCapacityForm" },
        { type: "css", value: "#MaximumMedicaidMemberCount" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"MaximumMedicaidMemberCount\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[4]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_MaximummedicaidmembeOption2"] = {
      strategies: [
        { type: "label", value: "Sole Proprietor" },
        { type: "exact-text", value: "Sole Proprietor" },
        { type: "text", value: "Sole Proprietor" },
        { type: "xpath", value: "//*[@id=\"Provider_OrganizationStructure_TaxclassificationTypesList_listbox\"]/li[6]/span[1]", anchor: "Provider_OrganizationStructure_TaxclassificationTypesList_listbox" },
        { type: "xpath", value: "//*[@id=\"Provider_OrganizationStructure_TaxclassificationTypesList-list\"]/div[3]/ul[1]/li[6]/span[1]", anchor: "Provider_OrganizationStructure_TaxclassificationTypesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#Provider_OrganizationStructure_TaxclassificationTypesList_listbox > li.k-list-item.k-hover:nth-of-type(6) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[8]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[6]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Licensenumber"] = {
      strategies: [
        { type: "id", value: "LicenseNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "License Number has a maximum length of 15 characters." },
        { type: "data-val-regex", value: "License Number is restricted to alphanumeric characters and special characters. Allowed characters are\u00a0[A-Z], [a-z], [0-9], @, #, &, $, ,(comma), .(dot), -, +, =, \u2018,\u201d." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)[A-Za-z0-9'\",@#&$().+=\\-][A-Za-z0-9'\",@#&$().+=\\-]*$" },
        { type: "data-val-required", value: "License Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "License Number Enter the provider's license number.", role: "textbox" },
        { type: "aria-labelledby", value: "License Number Enter the provider's license number." },
        { type: "label", value: "License Number" },
        { type: "name", value: "LicenseNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"LicenseNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "LicenseNumber_parent" },
        { type: "xpath", value: "//*[@id=\"LicenseEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "LicenseEditForm" },
        { type: "css", value: "#LicenseNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LicenseNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_LicensenumberOption"] = {
      strategies: [
        { type: "label", value: "Florida" },
        { type: "exact-text", value: "Florida" },
        { type: "text", value: "Florida" },
        { type: "xpath", value: "//*[@id=\"StateList_listbox\"]/li[11]/span[1]", anchor: "StateList_listbox" },
        { type: "xpath", value: "//*[@id=\"StateList-list\"]/div[3]/ul[1]/li[11]/span[1]", anchor: "StateList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#StateList_listbox > li.k-list-item.k-hover:nth-of-type(11) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[11]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_LicensenumberOption2"] = {
      strategies: [
        { type: "label", value: "OTHER - OTHER" },
        { type: "exact-text", value: "OTHER - OTHER" },
        { type: "text", value: "OTHER - OTHER" },
        { type: "xpath", value: "//*[@id=\"LicenseBoardList_listbox\"]/li[1]/span[1]", anchor: "LicenseBoardList_listbox" },
        { type: "xpath", value: "//*[@id=\"LicenseBoardList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "LicenseBoardList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LicenseBoardList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Licenseexpirationdate"] = {
      strategies: [
        { type: "id", value: "LicenseExpirationDate" },
        { type: "data-val", value: "true" },
        { type: "data-val-date", value: "End Date must represent a valid date in the format 'MM/DD/YYYY'." },
        { type: "data-val-minmax-date", value: "End Date must be within 01/01/1900 and 12/31/9999." },
        { type: "data-val-required", value: "End Date is a required field." },
        { type: "data-role", value: "datepicker" },
        { type: "data-val-length-max", value: "End Date has a maximum length of 10 characters." },
        { type: "role", value: "End Date Enter the date on which the license expires.", role: "combobox" },
        { type: "aria-labelledby", value: "End Date Enter the date on which the license expires." },
        { type: "label", value: "End Date" },
        { type: "name", value: "LicenseExpirationDate" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-haspopup", value: "grid" },
        { type: "aria-controls", value: "LicenseExpirationDate_dateview" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "xpath", value: "//*[@id=\"LicenseExpirationDate_parent\"]/div[2]/span[1]/input[1]", anchor: "LicenseExpirationDate_parent" },
        { type: "xpath", value: "//*[@id=\"LicenseEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]", anchor: "LicenseEditForm" },
        { type: "css", value: "#LicenseExpirationDate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"LicenseExpirationDate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Deanumber"] = {
      strategies: [
        { type: "id", value: "DEANumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "DEA Number has a maximum length of 9 characters." },
        { type: "data-val-regex", value: "DEA Number is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-val-required", value: "DEA Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "DEA Number Enter the provider's Drug Enforcement Agency license number.", role: "textbox" },
        { type: "aria-labelledby", value: "DEA Number Enter the provider's Drug Enforcement Agency license number." },
        { type: "label", value: "DEA Number" },
        { type: "name", value: "DEANumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"DEANumber_parent\"]/div[2]/span[1]/input[1]", anchor: "DEANumber_parent" },
        { type: "xpath", value: "//*[@id=\"DEAEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "DEAEditForm" },
        { type: "css", value: "#DEANumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"DEANumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[12]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ProviderMedicaidprogramsMedica"] = {
      strategies: [
        { type: "id", value: "Provider_MedicaidPrograms_MedicaidProgramQuestionValue_IDNo" },
        { type: "role", value: "No", role: "radio" },
        { type: "label", value: "No" },
        { type: "name", value: "Provider.MedicaidPrograms.MedicaidProgramQuestionValue.ID" },
        { type: "aria-describedby", value: "Provider_MedicaidPrograms_MedicaidProgramQuestionValueHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.MedicaidPrograms.MedicaidProgramQuestionValue_parent\"]/div[2]/div[1]/span[2]/input[1]", anchor: "Provider.MedicaidPrograms.MedicaidProgramQuestionValue_parent" },
        { type: "xpath", value: "//*[@id=\"divEnrollmentParticipationForNewGrid\"]/div[3]/div[1]/div[1]/div[2]/div[1]/span[2]/input[1]", anchor: "divEnrollmentParticipationForNewGrid" },
        { type: "css", value: "#Provider_MedicaidPrograms_MedicaidProgramQuestionValue_IDNo" },
        { type: "css", value: "input.k-radio" },
        { type: "css", value: "input[name=\"Provider.MedicaidPrograms.MedicaidProgramQuestionValue.ID\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[7]/div[3]/div[1]/div[1]/div[2]/div[1]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Clianumber"] = {
      strategies: [
        { type: "id", value: "CliaNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "CLIA Number has a maximum length of 10 characters." },
        { type: "data-val-regex", value: "CLIA Number is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-val-required", value: "CLIA Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "CLIA Number Enter the CLIA number.", role: "textbox" },
        { type: "aria-labelledby", value: "CLIA Number Enter the CLIA number." },
        { type: "label", value: "CLIA Number" },
        { type: "name", value: "CliaNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CliaNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "CliaNumber_parent" },
        { type: "xpath", value: "//*[@id=\"CLIACertificationEditForm\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]", anchor: "CLIACertificationEditForm" },
        { type: "css", value: "#CliaNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CliaNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[1]/div[2]/span[1]/input[1]" },
      ],
      component: "autocomplete",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_ClianumberOption"] = {
      strategies: [
        { type: "label", value: "2 - Waiver" },
        { type: "exact-text", value: "2 - Waiver" },
        { type: "text", value: "2 - Waiver" },
        { type: "xpath", value: "//*[@id=\"CertificationTypeList_listbox\"]/li[1]/span[1]", anchor: "CertificationTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"CertificationTypeList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "CertificationTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#CertificationTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_CliaenddateOption"] = {
      strategies: [
        { type: "label", value: "Professional Liability" },
        { type: "exact-text", value: "Professional Liability" },
        { type: "text", value: "Professional Liability" },
        { type: "xpath", value: "//*[@id=\"TypeOfCarrierList_listbox\"]/li[1]/span[1]", anchor: "TypeOfCarrierList_listbox" },
        { type: "xpath", value: "//*[@id=\"TypeOfCarrierList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "TypeOfCarrierList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TypeOfCarrierList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Carriername"] = {
      strategies: [
        { type: "id", value: "CarrierName" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Name of Carrier has a maximum length of 100 characters." },
        { type: "data-val-regex", value: "Name of Carrier contains invalid characters. Acceptable characters are [A-Z] [a-z] [0-9] Space ! @ $ & ( ) _ + - \" ' , . ? # /." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9_'\".?!,()\\-+@&$#/])([\\sA-Za-z0-9_'\".?!,()\\-+@&$#/])+$" },
        { type: "data-val-required", value: "Name of Carrier is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Name of Carrier Name of Carrier", role: "textbox" },
        { type: "aria-labelledby", value: "Name of Carrier Name of Carrier" },
        { type: "label", value: "Name of Carrier" },
        { type: "name", value: "CarrierName" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CarrierName_parent\"]/div[2]/span[1]/input[1]", anchor: "CarrierName_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[2]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CarrierName" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CarrierName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Policynumber"] = {
      strategies: [
        { type: "id", value: "PolicyNumber" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Policy Number has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Policy Number is restricted to alphanumeric characters and special characters. Allowed characters are [A-Z], [a-z], [0-9], @, #, &, $, ,(comma), .(dot), -, +, =, \u2018,\u201d.]" },
        { type: "data-val-regex-pattern", value: "^(?!0+$)[A-Za-z0-9'\",@#&$().+=\\-][A-Za-z0-9'\",@#&$().+=\\-]*$" },
        { type: "data-val-required", value: "Policy Number is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Policy Number Policy Number", role: "textbox" },
        { type: "aria-labelledby", value: "Policy Number Policy Number" },
        { type: "label", value: "Policy Number" },
        { type: "name", value: "PolicyNumber" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"PolicyNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "PolicyNumber_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#PolicyNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"PolicyNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[3]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Coverageamountaggregate"] = {
      strategies: [
        { type: "id", value: "CoverageAmountAggregate" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Coverage Amount Aggregate has a maximum length of 11 characters." },
        { type: "data-val-number", value: "Coverage Amount Aggregate is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Coverage Amount Aggregate is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Coverage Amount Aggregate is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Coverage Amount Aggregate Coverage Amount Aggregate", role: "textbox" },
        { type: "aria-labelledby", value: "Coverage Amount Aggregate Coverage Amount Aggregate" },
        { type: "label", value: "Coverage Amount Aggregate" },
        { type: "name", value: "CoverageAmountAggregate" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CoverageAmountAggregate_parent\"]/div[2]/span[1]/input[1]", anchor: "CoverageAmountAggregate_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[4]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CoverageAmountAggregate" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CoverageAmountAggregate\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_Coverageamountperoccurrence"] = {
      strategies: [
        { type: "id", value: "CoverageAmountPerOccurrence" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Coverage Amount Per Occurrence has a maximum length of 11 characters." },
        { type: "data-val-number", value: "Coverage Amount Per Occurrence is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex", value: "Coverage Amount Per Occurrence is restricted to numeric characters only [0-9]." },
        { type: "data-val-regex-pattern", value: "^([0-9])*$" },
        { type: "data-val-required", value: "Coverage Amount Per Occurrence is a required field." },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Coverage Amount Per Occurrence Coverage Amount Per Occurrence", role: "textbox" },
        { type: "aria-labelledby", value: "Coverage Amount Per Occurrence Coverage Amount Per Occurrence" },
        { type: "label", value: "Coverage Amount Per Occurrence" },
        { type: "name", value: "CoverageAmountPerOccurrence" },
        { type: "aria-disabled", value: "false" },
        { type: "xpath", value: "//*[@id=\"CoverageAmountPerOccurrence_parent\"]/div[2]/span[1]/input[1]", anchor: "CoverageAmountPerOccurrence_parent" },
        { type: "xpath", value: "//*[@id=\"MalpracticeInsuranceEditForm\"]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]", anchor: "MalpracticeInsuranceEditForm" },
        { type: "css", value: "#CoverageAmountPerOccurrence" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"CoverageAmountPerOccurrence\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[2]/div[5]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_AddNewLanguage"] = {
      strategies: [
        { type: "data-card-role", value: "cardaddbutton" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"LanguageId\"]/input[9]", anchor: "LanguageId" },
        { type: "xpath", value: "//*[@id=\"divLanguagesSpoken\"]/div[3]/div[1]/input[9]", anchor: "divLanguagesSpoken" },
        { type: "css", value: "input.primary-button" },
        { type: "css", value: "div#LanguageId > input.k-button.primary-button:nth-of-type(9)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[2]/div[2]/div[3]/div[1]/input[9]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnddateOption"] = {
      strategies: [
        { type: "label", value: "Spanish" },
        { type: "exact-text", value: "Spanish" },
        { type: "text", value: "Spanish" },
        { type: "xpath", value: "//*[@id=\"LanguageSpokenTypesList_listbox\"]/li[4]/span[1]", anchor: "LanguageSpokenTypesList_listbox" },
        { type: "xpath", value: "//*[@id=\"LanguageSpokenTypesList-list\"]/div[3]/ul[1]/li[4]/span[1]", anchor: "LanguageSpokenTypesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#LanguageSpokenTypesList_listbox > li.k-list-item.k-hover:nth-of-type(4) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[4]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_rdo_ProviderEnrollmentediinformati"] = {
      strategies: [
        { type: "id", value: "okButton" },
        { type: "data-dismiss", value: "modal" },
        { type: "role", value: "Yes", role: "radio" },
        { type: "label", value: "Yes" },
        { type: "name", value: "Provider.EnrollmentEDIInformation.ElectronicClaimsSubmissionParticipation.ElectronicClaimsSubmissionParticipationQuestion.ID" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"msgButtonRow\"]/div[1]/input[2]", anchor: "msgButtonRow" },
        { type: "xpath", value: "//*[@id=\"modalMessagePopup\"]/div[1]/div[2]/div[1]/input[2]", anchor: "modalMessagePopup" },
        { type: "css", value: "#okButton" },
        { type: "css", value: "input#okButton" },
        { type: "css", value: "#Provider_EnrollmentEDIInformation_ElectronicClaimsSubmissionParticipation_ElectronicClaimsSubmissionParticipationQuestion_IDYes" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[2]/div[1]/div[2]/div[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_mnu_PrintPreview"] = {
      strategies: [
        { type: "id", value: "MCBMenu.PrintPreview" },
        { type: "role", value: "Print Preview", role: "menuitem" },
        { type: "label", value: "Print Preview" },
        { type: "exact-text", value: "Print Preview" },
        { type: "text", value: "Print Preview" },
        { type: "xpath", value: "//*[@id=\"mcbMenu\"]/li[8]", anchor: "mcbMenu" },
        { type: "xpath", value: "//*[@id=\"mcbContentBar\"]/div[1]/ul[1]/li[8]", anchor: "mcbContentBar" },
        { type: "css", value: "#MCBMenu\\.PrintPreview" },
        { type: "css", value: "li.k-item.k-menu-item.k-hover" },
        { type: "css", value: "li#MCBMenu.PrintPreview" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[4]/div[1]/div[1]/ul[1]/li[8]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_Checkednodes"] = {
      strategies: [
        { type: "id", value: "_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "role", value: "Select All", role: "checkbox" },
        { type: "aria-label", value: "Select All" },
        { type: "aria-labelledby", value: "_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "label", value: "Select All" },
        { type: "name", value: "checkedNodes" },
        { type: "xpath", value: "//*[@id=\"EnrollmentTOCTreeView_tv_active\"]/span[1]/span[2]/input[1]", anchor: "EnrollmentTOCTreeView_tv_active" },
        { type: "xpath", value: "//*[@id=\"EnrollmentTOCTreeView\"]/ul[1]/li[1]/span[1]/span[2]/input[1]", anchor: "EnrollmentTOCTreeView" },
        { type: "css", value: "#_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "css", value: "input[name=\"checkedNodes\"]" },
        { type: "css", value: "input#_25836d52-8791-4235-96da-4021c8a4dace" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[5]/div[1]/div[4]/div[1]/div[3]/div[2]/div[2]/div[2]/div[1]/div[1]/ul[1]/li[1]/span[1]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Print"] = {
      strategies: [
        { type: "id", value: "PrintPreviewBtn" },
        { type: "role", value: "Print", role: "button" },
        { type: "label", value: "Print" },
        { type: "exact-text", value: "Print" },
        { type: "text", value: "Print" },
        { type: "xpath", value: "//*[@id=\"pnlPrintPreviewBody\"]/div[3]/span[1]/button[1]", anchor: "pnlPrintPreviewBody" },
        { type: "xpath", value: "//*[@id=\"divPrintPreviewMCBPanel\"]/div[2]/div[3]/span[1]/button[1]", anchor: "divPrintPreviewMCBPanel" },
        { type: "css", value: "#PrintPreviewBtn" },
        { type: "css", value: "button.primary-button" },
        { type: "css", value: "button#PrintPreviewBtn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[5]/div[1]/div[4]/div[1]/div[3]/div[2]/div[3]/span[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption2"] = {
      strategies: [
        { type: "label", value: "United States" },
        { type: "exact-text", value: "United States" },
        { type: "text", value: "United States" },
        { type: "xpath", value: "//*[@id=\"EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox\"]/li[1]/span[1]", anchor: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox" },
        { type: "xpath", value: "//*[@id=\"EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList-list\"]/div[3]/ul[1]/li[1]/span[1]", anchor: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_CountriesList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "css", value: "ul#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_1__EnrollSelfDiscGeneralDetailsQuestionTwo_Address_CountriesList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[14]/div[1]/div[1]/div[2]/div[3]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EnrollmentselfdiscloOption7"] = {
      strategies: [
        { type: "label", value: "Managing Employee" },
        { type: "exact-text", value: "Managing Employee" },
        { type: "text", value: "Managing Employee" },
        { type: "xpath", value: "//*[@id=\"RelationshipWithOrganizationList_listbox\"]/li[3]/span[1]", anchor: "RelationshipWithOrganizationList_listbox" },
        { type: "xpath", value: "//*[@id=\"RelationshipWithOrganizationList-list\"]/div[3]/ul[1]/li[3]/span[1]", anchor: "RelationshipWithOrganizationList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#RelationshipWithOrganizationList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[16]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_FullnameTitle"] = {
      strategies: [
        { type: "id", value: "FullName_Title" },
        { type: "data-val-length-max", value: "Title has a maximum length of 40 characters." },
        { type: "data-val-regex", value: "Title contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Title Title as it should appear on written communication.", role: "textbox" },
        { type: "aria-labelledby", value: "Title Title as it should appear on written communication." },
        { type: "label", value: "Title" },
        { type: "name", value: "FullName.Title" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Title_parent\"]/div[2]/span[1]/input[1]", anchor: "Title_parent" },
        { type: "xpath", value: "//*[@id=\"divManagingIndividualQuestionOne\"]/div[2]/div[2]/span[1]/input[1]", anchor: "divManagingIndividualQuestionOne" },
        { type: "css", value: "#FullName_Title" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"FullName.Title\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[2]/div[1]/div[1]/div[1]/form[1]/div[3]/div[1]/div[2]/div[3]/div[1]/fieldset[1]/div[1]/div[4]/div[2]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption6"] = {
      strategies: [
        { type: "label", value: "File Transfer" },
        { type: "exact-text", value: "File Transfer" },
        { type: "text", value: "File Transfer" },
        { type: "xpath", value: "//*[@id=\"TransmissionMethodTypeList_listbox\"]/li[5]/span[1]", anchor: "TransmissionMethodTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"TransmissionMethodTypeList-list\"]/div[3]/ul[1]/li[5]/span[1]", anchor: "TransmissionMethodTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#TransmissionMethodTypeList_listbox > li.k-list-item.k-hover:nth-of-type(5) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[11]/div[1]/div[1]/div[1]/div[3]/ul[1]/li[5]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_EffectivedateOption7"] = {
      strategies: [
        { type: "label", value: "Federal W-9 Form" },
        { type: "exact-text", value: "Federal W-9 Form" },
        { type: "text", value: "Federal W-9 Form" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[3]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[3]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(3) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[13]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[3]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_SelectFiles"] = {
      strategies: [
        { type: "id", value: "files" },
        { type: "data-role", value: "upload" },
        { type: "label", value: "Select Files..." },
        { type: "aria-label", value: "Select Files..." },
        { type: "aria-labelledby", value: "files" },
        { type: "name", value: "files" },
        { type: "exact-text", value: "Select Files..." },
        { type: "text", value: "Select Files..." },
        { type: "aria-hidden", value: "true" },
        { type: "xpath", value: "//*[@id=\"divUploadFile\"]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]", anchor: "divUploadFile" },
        { type: "xpath", value: "//*[@id=\"AttachmentEditForm\"]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[3]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]", anchor: "AttachmentEditForm" },
        { type: "css", value: "span.k-button-text" },
        { type: "css", value: "div.editor-field:nth-of-type(2) > div.k-upload.k-upload-async:nth-of-type(1) > div.k-dropzone.k-upload-dropzone > div.k-upload-button-wrap > div.k-button.k-upload-button > span.k-button-text" },
        { type: "css", value: "#files" },
        { type: "xpath-absolute", value: "/html/body[1]/div[10]/div[2]/div[1]/div[1]/form[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[3]/fieldset[1]/div[1]/div[3]/div[2]/div[1]/div[1]/div[1]/div[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption3"] = {
      strategies: [
        { type: "label", value: "Physician\u2019s board certification: Evidence of current board certification by ABMS, AOA, ABOMS, ABPS, ABOPPM, RCPSG, CFPC or RCPCS" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[2]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[2]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[15]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption4"] = {
      strategies: [
        { type: "label", value: "CSR Certificate" },
        { type: "exact-text", value: "CSR Certificate" },
        { type: "text", value: "CSR Certificate" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption5"] = {
      strategies: [
        { type: "label", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "exact-text", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "text", value: "Curriculum vitae: List current position and a continuous five-year work history, including month and year" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[19]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption6"] = {
      strategies: [
        { type: "label", value: "Liability Insurance Declaration Page" },
        { type: "exact-text", value: "Liability Insurance Declaration Page" },
        { type: "text", value: "Liability Insurance Declaration Page" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[2]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[2]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(2) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[21]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[2]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_opt_TypeHereToSearchOption7"] = {
      strategies: [
        { type: "label", value: "License" },
        { type: "exact-text", value: "License" },
        { type: "text", value: "License" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList_listbox\"]/li[1]/span[1]", anchor: "AttachmentTypeList_listbox" },
        { type: "xpath", value: "//*[@id=\"AttachmentTypeList-list\"]/div[4]/ul[1]/li[1]/span[1]", anchor: "AttachmentTypeList-list" },
        { type: "css", value: "span.k-list-item-text" },
        { type: "css", value: "ul#AttachmentTypeList_listbox > li.k-list-item.k-hover:nth-of-type(1) > span.k-list-item-text" },
        { type: "xpath-absolute", value: "/html/body[1]/div[23]/div[1]/div[1]/div[2]/div[4]/ul[1]/li[1]/span[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_ProviderLstmcoconsent0Ismcocon"] = {
      strategies: [
        { type: "id", value: "Provider_LstMCOConsent_0__IsMCOConsentSigned" },
        { type: "data-role", value: "checkbox" },
        { type: "data-val-length-max", value: "I Agree has a maximum length of 10 characters." },
        { type: "data-val-required", value: "I Agree is a required field." },
        { type: "role", value: "I Agree", role: "checkbox" },
        { type: "label", value: "I Agree" },
        { type: "name", value: "Provider.LstMCOConsent[0].IsMCOConsentSigned" },
        { type: "aria-describedby", value: "Provider_LstMCOConsent_0__IsMCOConsentSignedHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.LstMCOConsent[0].IsMCOConsentSigned_parent\"]/div[2]/span[2]/input[1]", anchor: "Provider.LstMCOConsent[0].IsMCOConsentSigned_parent" },
        { type: "xpath", value: "//*[@id=\"divMCOConsentFormContainer\"]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[1]/div[2]/span[2]/input[1]", anchor: "divMCOConsentFormContainer" },
        { type: "css", value: "#Provider_LstMCOConsent_0__IsMCOConsentSigned" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"Provider.LstMCOConsent[0].IsMCOConsentSigned\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[1]/div[2]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderLstmcoconsent0Personna"] = {
      strategies: [
        { type: "id", value: "Provider_LstMCOConsent_0__PersonName_Middle" },
        { type: "data-val-length-max", value: "Middle Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Middle Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Middle Name Enter the Middle Name. This field is optional.", role: "textbox" },
        { type: "aria-labelledby", value: "Middle Name Enter the Middle Name. This field is optional." },
        { type: "label", value: "Middle Name" },
        { type: "name", value: "Provider.LstMCOConsent[0].PersonName.Middle" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.LstMCOConsent[0].PersonName.Middle_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.LstMCOConsent[0].PersonName.Middle_parent" },
        { type: "xpath", value: "//*[@id=\"divMCOConsentFormContainer\"]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[2]/div[4]/div[2]/span[1]/input[1]", anchor: "divMCOConsentFormContainer" },
        { type: "css", value: "#Provider_LstMCOConsent_0__PersonName_Middle" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.LstMCOConsent[0].PersonName.Middle\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[3]/div[1]/div[2]/div[1]/fieldset[1]/div[2]/div[4]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_Proceed"] = {
      strategies: [
        { type: "id", value: "proceedButton" },
        { type: "role", value: "Proceed", role: "button" },
        { type: "aria-labelledby", value: "Proceed" },
        { type: "label", value: "Proceed" },
        { type: "title", value: "Proceed" },
        { type: "xpath", value: "//*[@id=\"divSubmit\"]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]", anchor: "divSubmit" },
        { type: "xpath", value: "//*[@id=\"step23\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]", anchor: "step23" },
        { type: "css", value: "#proceedButton" },
        { type: "css", value: "input.btn-spacer-right" },
        { type: "css", value: "input#proceedButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[2]/div[1]/div[9]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_chk_ProviderAgreementLstagreementp"] = {
      strategies: [
        { type: "id", value: "Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAccept" },
        { type: "data-role", value: "checkbox" },
        { type: "data-val-required", value: "I Accept is a required field." },
        { type: "role", value: "I Accept", role: "checkbox" },
        { type: "label", value: "I Accept" },
        { type: "name", value: "Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept" },
        { type: "aria-describedby", value: "Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAcceptHelpDesc" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept_parent\"]/div[2]/span[2]/input[1]", anchor: "Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept_parent" },
        { type: "xpath", value: "//*[@id=\"agreementAccept\"]/div[1]/div[2]/span[2]/input[1]", anchor: "agreementAccept" },
        { type: "css", value: "#Provider_Agreement_LstAgreementPDFInformation_0__PEAgreementAccept" },
        { type: "css", value: "input.editor-control" },
        { type: "css", value: "input[name=\"Provider.Agreement.LstAgreementPDFInformation[0].PEAgreementAccept\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[4]/div[1]/div[3]/div[1]/div[6]/div[1]/div[2]/span[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_RequestVerificationCode"] = {
      strategies: [
        { type: "id", value: "requestVerificationCodeButton" },
        { type: "role", value: "Request Verification Code", role: "button" },
        { type: "aria-labelledby", value: "Request Verification Code" },
        { type: "label", value: "Request Verification Code" },
        { type: "title", value: "Request Verification Code" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"signatureDiv\"]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]", anchor: "signatureDiv" },
        { type: "xpath", value: "//*[@id=\"divSubmit\"]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]", anchor: "divSubmit" },
        { type: "css", value: "#requestVerificationCodeButton" },
        { type: "css", value: "input#requestVerificationCodeButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[1]/input[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_txt_ProviderAgreementVerificationc"] = {
      strategies: [
        { type: "id", value: "Provider_Agreement_VerificationCode" },
        { type: "data-val-length-max", value: "Verification Code has a maximum length of 8 characters." },
        { type: "data-val-regex", value: "Verification Code is restricted to alphanumeric characters only [A-Z], [a-z], [0-9]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z0-9]|[^\\x00-\\x7F])*$" },
        { type: "data-role", value: "textbox" },
        { type: "role", value: "Verification Code Verification Code", role: "textbox" },
        { type: "aria-labelledby", value: "Verification Code Verification Code" },
        { type: "label", value: "Verification Code" },
        { type: "name", value: "Provider.Agreement.VerificationCode" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "xpath", value: "//*[@id=\"Provider.Agreement.VerificationCode_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.Agreement.VerificationCode_parent" },
        { type: "xpath", value: "//*[@id=\"signatureDiv\"]/div[4]/div[1]/div[7]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]", anchor: "signatureDiv" },
        { type: "css", value: "#Provider_Agreement_VerificationCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.Agreement.VerificationCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[5]/div[1]/fieldset[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[5]/div[4]/div[1]/div[7]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ProviderEnrollmentPage_btn_OpenPdf"] = {
      strategies: [
        { type: "id", value: "fallbackOpenButton" },
        { type: "data-l10n-id", value: "pdfjs-embed-fallback-open-button" },
        { type: "role", value: "Open PDF", role: "button" },
        { type: "label", value: "Open PDF" },
        { type: "exact-text", value: "Open PDF" },
        { type: "text", value: "Open PDF" },
        { type: "xpath", value: "//*[@id=\"fallbackContainer\"]/button[1]", anchor: "fallbackContainer" },
        { type: "css", value: "#fallbackOpenButton" },
        { type: "css", value: "button.primary" },
        { type: "css", value: "button#fallbackOpenButton" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["txt_LastName"] = {
      strategies: [
        { type: "id", value: "Provider_ProviderName_PersonName_Last" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "Last Name has a maximum length of 50 characters." },
        { type: "data-val-regex", value: "Last Name contains invalid characters: Must start with a letter. Allowed characters: letters, single spaces, and [' , . -]." },
        { type: "data-val-regex-pattern", value: "^([A-Za-z'.,\\-][A-Z a-z'.,\\-]*[A-Za-z'.,\\-]|[A-Za-z'.,\\-])$" },
        { type: "data-role", value: "textbox" },
        { type: "data-val-required", value: "Last Name is a required field." },
        { type: "role", value: "Last Name Enter the Last Name.", role: "textbox" },
        { type: "aria-labelledby", value: "Last Name Enter the Last Name." },
        { type: "label", value: "Last Name" },
        { type: "name", value: "Provider.ProviderName.PersonName.Last" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-hidden", value: "false" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.PersonNameDiscGeneral.Last_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Provider.ProviderName.PersonName.Last_parent\"]/div[2]/span[1]/input[1]", anchor: "Provider.ProviderName.PersonName.Last_parent" },
        { type: "xpath", value: "//*[@id=\"NewEnrollmentPersonNameFirst\"]/div[2]/div[2]/span[1]/input[1]", anchor: "NewEnrollmentPersonNameFirst" },
        { type: "css", value: "#Provider_ProviderName_PersonName_Last" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"Provider.ProviderName.PersonName.Last\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[7]/main[1]/form[1]/div[6]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["txt_TypeHereToSearch"] = {
      strategies: [
        { type: "data-appmap-search", value: "1" },
        { type: "role", value: "Type Here to Search", role: "searchbox" },
        { type: "label", value: "Type Here to Search" },
        { type: "aria-labelledby", value: "TaxonomyList" },
        { type: "placeholder", value: "Type Here to Search" },
        { type: "aria-haspopup", value: "listbox" },
        { type: "aria-autocomplete", value: "list" },
        { type: "aria-disabled", value: "false" },
        { type: "aria-readonly", value: "false" },
        { type: "aria-controls", value: "TaxonomyList_listbox" },
        { type: "aria-activedescendant", value: "77bbd2b0-6711-460f-bdb8-29e9ab9b901a" },
        { type: "aria-busy", value: "false" },
        { type: "xpath", value: "//*[@id=\"pubPrvEnrllPage\"]/div[17]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "pubPrvEnrllPage" },
        { type: "xpath", value: "//*[@id=\"pubPrvEnrllPage\"]/div[15]/div[1]/div[1]/div[1]/span[1]/input[1]", anchor: "pubPrvEnrllPage" },
        { type: "css", value: "input.k-input-inner" },
        { type: "css", value: "div.k-animation-container.k-animation-container-shown:nth-of-type(17) > div.k-child-animation-container > div.k-list-container.k-popup > div.k-list-filter:nth-of-type(1) > span.k-searchbox.k-input > input.k-input-inner" },
        { type: "css", value: "div.k-animation-container.k-animation-container-shown:nth-of-type(15) > div.k-child-animation-container > div.k-list-container.k-popup > div.k-list-filter:nth-of-type(1) > span.k-searchbox.k-input > input.k-input-inner" },
        { type: "xpath-absolute", value: "/html/body[1]/div[17]/div[1]/div[1]/div[1]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["txt_EmergencyPhoneNumber"] = {
      strategies: [
        { type: "id", value: "ServiceLocation_ServiceLocHoursAfter_PhoneNumber" },
        { type: "data-val-regex", value: "Enter Valid Phone Number." },
        { type: "data-val-regex-pattern", value: "^(?!(^\\(?(0{3})\\)?( |-|\\.)?0{3}( |-|\\.)?0{4}$))(^\\(?(\\d{3,3})\\)?( |-|\\.)?\\d{3,3}( |-|\\.)?\\d{4,4}$)" },
        { type: "data-role", value: "maskedtextbox" },
        { type: "data-val-required", value: "Emergency Phone Number is a required field." },
        { type: "role", value: "Emergency Phone Number Enter the phone number for after- hours service.", role: "textbox" },
        { type: "aria-labelledby", value: "Emergency Phone Number Enter the phone number for after- hours service." },
        { type: "label", value: "Emergency Phone Number" },
        { type: "name", value: "ServiceLocation.ServiceLocHoursAfter.PhoneNumber" },
        { type: "aria-placeholder", value: "000-000-0000" },
        { type: "xpath", value: "//*[@id=\"ServiceLocation.ServiceLocHoursAfter.PhoneNumber_parent\"]/div[2]/span[1]/input[1]", anchor: "ServiceLocation.ServiceLocHoursAfter.PhoneNumber_parent" },
        { type: "xpath", value: "//*[@id=\"serLocationAdd\"]/div[8]/div[2]/span[1]/input[1]", anchor: "serLocationAdd" },
        { type: "css", value: "#ServiceLocation_ServiceLocHoursAfter_PhoneNumber" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"ServiceLocation.ServiceLocHoursAfter.PhoneNumber\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/div[1]/div[1]/fieldset[1]/div[18]/div[1]/div[4]/div[1]/div[1]/div[1]/div[8]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["txt_ZIPCode"] = {
      strategies: [
        { type: "id", value: "EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_PostalCode" },
        { type: "data-val", value: "true" },
        { type: "data-val-length-max", value: "ZIP Code has a maximum length of 10 characters." },
        { type: "data-val-regex", value: "ZIP Code contains invalid numbers. The value needs to be in the format nnnnn or nnnnn-nnnn." },
        { type: "data-val-regex-pattern", value: "^(?!0+$)(?!00000)[0-9]{5}[- /]?([0-9]{4})?$" },
        { type: "data-val-required", value: "ZIP Code is a required field." },
        { type: "data-role", value: "maskedtextbox" },
        { type: "role", value: "ZIP Code Enter ZIP Code.", role: "textbox" },
        { type: "aria-labelledby", value: "ZIP Code Enter ZIP Code." },
        { type: "label", value: "ZIP Code" },
        { type: "name", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[0].EnrollSelfDiscGeneralDetailsQuestionThree.Address.PostalCode" },
        { type: "aria-placeholder", value: "00000-0000" },
        { type: "aria-invalid", value: "true" },
        { type: "aria-describedby", value: "EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[1].EnrollSelfDiscGeneralDetailsQuestionTwo.Address.PostalCode_validationMessage" },
        { type: "xpath", value: "//*[@id=\"Address.PostalCode_parent\"]/div[2]/span[1]/input[1]", anchor: "Address.PostalCode_parent" },
        { type: "xpath", value: "//*[@id=\"disclosure80\"]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]", anchor: "disclosure80" },
        { type: "css", value: "#EnrollmentSelfDisclosureGroups_8__EnrollmentSelfDisclosureGroupQuestions_0__EnrollSelfDiscGeneralDetailsQuestionThree_Address_PostalCode" },
        { type: "css", value: "input.editor-control.k-input-inner" },
        { type: "css", value: "input[name=\"EnrollmentSelfDisclosureGroups[8].EnrollmentSelfDisclosureGroupQuestions[0].EnrollSelfDiscGeneralDetailsQuestionThree.Address.PostalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[9]/div[2]/div[1]/div[1]/div[1]/form[1]/div[3]/div[1]/div[3]/fieldset[1]/div[3]/div[9]/div[1]/div[2]/div[1]/div[3]/div[1]/div[1]/div[6]/div[2]/span[1]/input[1]" },
      ],
      component: "none",
    };
  }
}
