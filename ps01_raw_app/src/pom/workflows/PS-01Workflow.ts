import { Pages } from '../pages/Pages';

export class PS01Workflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async RecordedJourneyReplayedFromRawLog(data: any = {}) {
    // navigate on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
    }
    // click on HomePage HomePage_btn_MainMenu
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "HomePage_btn_MainMenu", this.components);
    }
    // click on HomePage HomePage_mnu_ProviderEnrollment
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "HomePage_mnu_ProviderEnrollment", this.components);
    }
    // hover on HomePage HomePage_mnu_ProviderEnrollment
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('hover', "HomePage_mnu_ProviderEnrollment", this.components);
    }
    // click on HomePage HomePage_mnu_NewEnrollment
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "HomePage_mnu_NewEnrollment", this.components);
    }
    // see_element on ProviderEnrollmentCreatePage input#nextButton
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage div.content-panel-bdy:nth-of-type(2) > div.panel-body > div.editor-section > div:nth-of-type(1) > div.container > h3
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage div#step1 > div.row:nth-of-type(2) > div.content-panel-container > div.content-panel-hdr:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage div.content-panel-bdy:nth-of-type(2) > div.panel-body > div.editor-section > div:nth-of-type(1) > div.container > p:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Start
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Start", this.components);
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddressconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPassword
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPassword", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPasswordconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPasswordconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsProviderreference
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsProviderreference", this.components, "");
    }
    // see_element on ProviderEnrollmentCreatePage div#toc > div.container:nth-of-type(2) > div.rowpad:nth-of-type(1) > div.toc-main-title:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage h1#activeScreen
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage div#modalMessagePopup > div.panel-body-modal.modal-msg-content > div.clear-n-pad:nth-of-type(1) > p:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // see_element on ProviderEnrollmentCreatePage div#modalMessagePopup > div.panel-body-modal.modal-msg-content > div.clear-n-pad:nth-of-type(1) > p:nth-of-type(2)
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Register
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Register", this.components);
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Okbutton", this.components);
    }
    // clickbytext on ProviderEnrollmentCreatePage Individual
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Individual"] ?? "Individual");
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Okbutton", this.components);
    }
    // clickbytext on ProviderEnrollmentCreatePage Physician
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Physician"] ?? "Physician");
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Okbutton", this.components);
    }
    // clickbytext on ProviderEnrollmentCreatePage AddressMCE
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["AddressMCE"] ?? "AddressMCE");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ProviderProvidernamePersonnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ProviderProvidernamePersonnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ProviderProvidernamePersonnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ProviderProvidernamePersonnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ProviderIndividualproviderBirthdate
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ProviderIndividualproviderBirthdate", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ProviderNationalprovideridentifier
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ProviderNationalprovideridentifier", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ProviderTaxidentificationSsn
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ProviderTaxidentificationSsn", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage English
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["English"] ?? "English");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressCity", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage District of Columbia
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["District of Columbia"] ?? "District of Columbia");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressPostalcode
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactAddressPostalcode", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage Work
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactPhonenumberPhonenumber
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactPhonenumberPhonenumber", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddressconfirmation", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage Email
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Email"] ?? "Email");
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_btn_Start
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCreatePage_btn_Start", this.components);
    }
    // see_element on ProviderEnrollmentSpecialitiesPage input#EnrollmentCriteria_ProviderTypeValue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#toc > div.container:nth-of-type(2) > div.rowpad:nth-of-type(1) > div.toc-main-title:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#divSpecialties > div.content-panel-container > div.content-panel-bdy:nth-of-type(3) > div.panel-body > div.row:nth-of-type(1) > p.instructional-text
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-done.k-step-success:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-current.k-step-focus:nth-of-type(2)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue2", this.components);
    }
    // see_element on ProviderEnrollmentSpecialitiesPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_AddNewSpecialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_AddNewSpecialty", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SelectAValue", this.components);
    }
    // check on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_chk_Isprimary
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentSpecialitiesPage_chk_Isprimary", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 316-Family Practitioner
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["316-Family Practitioner"] ?? "316-Family Practitioner");
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_Effectivedate", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 207Q00000X - Family Medicine Physician
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["207Q00000X - Family Medicine Physician"] ?? "207Q00000X - Family Medicine Physician");
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#specialityModelEditStatus > div.msg-inline.msg-inline-error > ul > li
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save", this.components);
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_Effectivedate", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_AddNewSpecialty2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_AddNewSpecialty2", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 310-Allergist
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["310-Allergist"] ?? "310-Allergist");
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_Effectivedate", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_TypeHereToSearch", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_TypeHereToSearch", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 207K00000X - Allergy & Immunology Physician
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["207K00000X - Allergy & Immunology Physician"] ?? "207K00000X - Allergy & Immunology Physician");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_lnk_AddNewSpecialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_lnk_AddNewSpecialty", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 310-Allergist
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["310-Allergist"] ?? "310-Allergist");
    }
    // fill on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSpecialitiesPage_txt_Effectivedate", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 207K00000X - Allergy & Immunology Physician
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["207K00000X - Allergy & Immunology Physician"] ?? "207K00000X - Allergy & Immunology Physician");
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div.card-container-frame > div.card-container > div.card-detail > div.row.display-flex:nth-of-type(1) > div.card-title-tools:nth-of-type(2) > span.fa-solid.fa-pen-to-square:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div.card-container-frame:nth-of-type(1) > div.card-container > div.card-detail > div.row.display-flex:nth-of-type(1) > div.card-title-tools:nth-of-type(2) > span.fa-solid.fa-pen-to-square:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 101YP1600X - Pastoral Counselor
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["101YP1600X - Pastoral Counselor"] ?? "101YP1600X - Pastoral Counselor");
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 101YP1600X - Pastoral Counselor
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["101YP1600X - Pastoral Counselor"] ?? "101YP1600X - Pastoral Counselor");
    }
    // see_element on ProviderEnrollmentSpecialitiesPage tbody#caf79827-b99b-4a6d-80c3-27fc7be32e96 > tr.k-table-row.k-master-row:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#SpecailtyCardsId1BoldTitle
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#SpecailtyCardsId1Title2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#SpecailtyCardsId2BoldTitle
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#SpecailtyCardsId2Title2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage div#SpecailtyCardsId2Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // see_element on ProviderEnrollmentSpecialitiesPage tbody#caf79827-b99b-4a6d-80c3-27fc7be32e96 > tr.k-table-row.k-master-row
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_DeleteCard
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_DeleteCard", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Okbutton", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Edit", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Delete
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Delete", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_Okbutton", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue3", this.components);
    }
    // see_element on ProviderEnrollmentServiceLocationPage div#toc > div.container:nth-of-type(2) > div.rowpad:nth-of-type(1) > div.toc-main-title:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_CreateNew2", this.components);
    }
    // check on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_chk_Isprimarylocation
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentServiceLocationPage_chk_Isprimarylocation", this.components);
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_LocationidentityName
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_LocationidentityName", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_PersonnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_PersonnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_PersonnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_PersonnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_AddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_AddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_AddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_AddressCity", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_AddressPostalcode
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_AddressPostalcode", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Travis
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Travis"] ?? "Travis");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_Emailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_Emailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_Emailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_Emailaddressconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterHoursafteranswer
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterHoursafteranswer", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_CreateNew3
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_CreateNew3", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_3
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_3", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Work
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_PhonenumberPhonenumber
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_PhonenumberPhonenumber", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_PhonenumberPhoneextension
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_PhonenumberPhoneextension", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save2", this.components);
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_AddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_AddressLine1", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_4
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_4", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Monday
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Monday"] ?? "Monday");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_5
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_5", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage 09:00 AM
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["09:00 AM"] ?? "09:00 AM");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_6
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_6", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage 09:45 AM
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["09:45 AM"] ?? "09:45 AM");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save3
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save3", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_7
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_7", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Work
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterPhonenumber
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterPhonenumber", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_8
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_8", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Accepting new patients
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Accepting new patients"] ?? "Accepting new patients");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_9
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_9", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage No Restrictions
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["No Restrictions"] ?? "No Restrictions");
    }
    // see_element on ProviderEnrollmentServiceLocationPage tbody#3d089423-f591-45c3-9a14-ca92452d4572 > tr.k-table-row.k-master-row
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterHoursafteranswer
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_ServicelocationServicelochoursafterHoursafteranswer", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save4
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save4", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Edit", this.components);
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_AddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_AddressLine1", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Cancel
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Cancel", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Yes", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save4
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save4", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue3", this.components);
    }
    // check on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelAddressCopyaddressinpayto
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelAddressCopyaddressinpayto", this.components);
    }
    // check on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelCopycontactinformationinpayto
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelCopycontactinformationinpayto", this.components);
    }
    // clickbytext on ProviderEnrollmentAddressesPage Service Location
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["Service Location"] ?? "Service Location");
    }
    // see_element on ProviderEnrollmentAddressesPage input#LocationPayTo_LocationModel_Address_CopyAddressInPayTo
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
    }
    // see_element on ProviderEnrollmentAddressesPage input#LocationPayTo_LocationModel_Address_Line1
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
    }
    // see_element on ProviderEnrollmentAddressesPage div#LocationModel.Address.AddressCopiedFromList_parent > div.editor-field:nth-of-type(2) > span.k-picker.k-dropdownlist:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
    }
    // see_element on ProviderEnrollmentAddressesPage input#LocationMailTo_LocationModel_Address_Line1
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
    }
    // click on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAddressesPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAddressesPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Edit", this.components);
    }
    // fill on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_txt_Maximummedicaidmembercount
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCapacitiesPage_txt_Maximummedicaidmembercount", this.components, "");
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Edit", this.components);
    }
    // fill on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_txt_Maximummedicaidmembercount
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCapacitiesPage_txt_Maximummedicaidmembercount", this.components, "");
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue2", this.components);
    }
    // clickbytext on ProviderEnrollmentOrganizationPage Individual
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.clickByText(data["Individual"] ?? "Individual");
    }
    // clickbytext on ProviderEnrollmentOrganizationPage Sole Proprietor
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.clickByText(data["Sole Proprietor"] ?? "Sole Proprietor");
    }
    // click on ProviderEnrollmentOrganizationPage ProviderEnrollmentOrganizationPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOrganizationPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentAssociationsPage ProviderEnrollmentAssociationsPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentAssociationsPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAssociationsPage_btn_SaveAndContinue2", this.components);
    }
    // see_element on ProviderEnrollmentCredentialInformationPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-done.k-step-success:nth-of-type(5) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
    }
    // see_element on ProviderEnrollmentCredentialInformationPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-done.k-step-success:nth-of-type(6) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
    }
    // see_element on ProviderEnrollmentCredentialInformationPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-done.k-step-success:nth-of-type(7) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
    }
    // see_element on ProviderEnrollmentCredentialInformationPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-current.k-step-focus:nth-of-type(8) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
    }
    // see_element on ProviderEnrollmentCredentialInformationPage div#toc > div.container:nth-of-type(2) > div.rowpad:nth-of-type(1) > div.toc-main-title:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licensenumber
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licensenumber", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage Florida
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["Florida"] ?? "Florida");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage OTHER - OTHER
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["OTHER - OTHER"] ?? "OTHER - OTHER");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licenseeffectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licenseeffectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licenseexpirationdate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licenseexpirationdate", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_CreateNew2", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Deanumber
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Deanumber", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Effectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Enddate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Enddate", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save3
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save3", this.components);
    }
    // select_radio on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_rdo_ProviderMedicaidprogramsMedicaidprogramquestionv
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentCredentialInformationPage_rdo_ProviderMedicaidprogramsMedicaidprogramquestionv", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licensenumber
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licensenumber", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage OTHER - OTHER
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["OTHER - OTHER"] ?? "OTHER - OTHER");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licenseeffectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licenseeffectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Licenseexpirationdate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Licenseexpirationdate", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_txt_Clianumber
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentTypeInformationPage_txt_Clianumber", this.components, "");
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentTypeInformationPage 2 - Waiver
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.clickByText(data["2 - Waiver"] ?? "2 - Waiver");
    }
    // see_element on ProviderEnrollmentTypeInformationPage tbody#f002e823-05a0-418d-8aea-ff6a0d8d9fca > tr.k-table-row.k-master-row
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
    }
    // fill on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_txt_Cliaeffectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentTypeInformationPage_txt_Cliaeffectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_txt_Cliaenddate
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentTypeInformationPage_txt_Cliaenddate", this.components, "");
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentOtherPage Professional Liability
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.clickByText(data["Professional Liability"] ?? "Professional Liability");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Carriername
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Carriername", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Policynumber
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Policynumber", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Coverageamountaggregate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Coverageamountaggregate", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Coverageamountperoccurrence
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Coverageamountperoccurrence", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Effectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Enddate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Enddate", this.components, "");
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_AddNewLanguage
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_AddNewLanguage", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentOtherPage Spanish
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.clickByText(data["Spanish"] ?? "Spanish");
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_Save3
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_Save3", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_rdo_ProviderMalpracticeinfogridId
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentOtherPage_rdo_ProviderMalpracticeinfogridId", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationElectronicclaims
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationElectronicclaims", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationClaimssignaturew
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationClaimssignaturew", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_mnu_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentEftPage_mnu_PrintPreview", this.components);
    }
    // check on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_chk_Checkednodes
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentEftPage_chk_Checkednodes", this.components);
    }
    // click on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_btn_Print
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentEftPage_btn_Print", this.components);
    }
    // see_element on ProviderEnrollmentEftPage input#_f4c399f6-a1a0-43e7-85b9-b238c9ef24ce
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
    }
    // see_element on ProviderEnrollmentEftPage input#_127586ee-dca0-4457-8977-89be1f3be85e
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
    }
    // see_element on ProviderEnrollmentEftPage input#_70897b9d-3b89-436f-9159-955ce5146668
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
    }
    // see_element on ProviderEnrollmentEftPage div#Provider.EFTEnrollmentQuestion_parent > div.editor-field:nth-of-type(2) > div.assoc-box-radio-btn-list-horz
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
    }
    // see_element on ProviderEnrollmentEftPage div#toc > div.container:nth-of-type(2) > div.rowpad:nth-of-type(1) > div.toc-main-title:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
    }
    // click on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_mnu_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentEftPage_mnu_PrintPreview", this.components);
    }
    // hover on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_mnu_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('hover', "ProviderEnrollmentEftPage_mnu_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentEftPage_btn_SaveAndContinue2", this.components);
    }
    // see_element on ProviderEnrollmentDisclosuresPage div#pageBody > main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li:nth-of-type(2)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li:nth-of-type(3)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li:nth-of-type(4)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage main > form.k-content > div.container:nth-of-type(1) > div.editor-validation-summary.validation-summary > ul.validation-errors > li:nth-of-type(5)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage table#d2d45a31-bf02-4c87-b050-ca31bfe9f7c4 > tbody.k-table-tbody > tr.k-table-row.k-master-row:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage table#d2d45a31-bf02-4c87-b050-ca31bfe9f7c4 > tbody.k-table-tbody > tr.k-table-row.k-table-alt-row:nth-of-type(2)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage table#d2d45a31-bf02-4c87-b050-ca31bfe9f7c4 > tbody.k-table-tbody > tr.k-table-row.k-master-row:nth-of-type(3)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage table#d2d45a31-bf02-4c87-b050-ca31bfe9f7c4 > tbody.k-table-tbody > tr.k-table-row.k-table-alt-row:nth-of-type(4)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // see_element on ProviderEnrollmentDisclosuresPage table#d2d45a31-bf02-4c87-b050-ca31bfe9f7c4 > tbody.k-table-tbody > tr.k-table-row.k-master-row:nth-of-type(5)
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_CreateNew2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage txt_No
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "txt_No", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo3", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo4
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo4", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo5
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo5", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo6
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo6", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo7
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo7", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo8
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo8", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo9
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups1EnrollmentSelfDiNo9", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups1Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups1Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups2EnrollmentSelfDiNo3", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups2Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups2Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups3EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups3EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups3Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups3Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups4EnrollmentSelfDiNo3", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups4Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups4Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups5EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups5EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups5Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups5Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups6Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups6Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups7EnrollmentSelfDiNo
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollmentSelfDisclosureGroups7EnrollmentSelfDiNo", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups7Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups7Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups8Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups8Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups9Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups9Enrollmentselfdi", this.components);
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_AddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_AddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_City
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_City", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_ZIPCode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_ZIPCode", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage United States
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["United States"] ?? "United States");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_3", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Work
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_PhoneNumber
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_PhoneNumber", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save2", this.components);
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_LastName
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_LastName", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage txt_FirstName
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "txt_FirstName", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressCity", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressPostalCode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_EnrollSelfDiscGeneralDetailsQuestionTwoAddressPostalCode", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_4
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_4", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage United States
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["United States"] ?? "United States");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_3", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Work
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Enrollmentselfdisclosuregroups8Enrollmentselfdisclosuregroup
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Enrollmentselfdisclosuregroups8Enrollmentselfdisclosuregroup", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_CreateNew2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollselfdiscsubcontownershipdetailsquestiontwoS
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollselfdiscsubcontownershipdetailsquestiontwoS", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save3", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_CreateNew2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Individualownershipquestion1Id
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Individualownershipquestion1Id", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save4
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save4", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_CreateNew2", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_5
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_5", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Managing Employee
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Managing Employee"] ?? "Managing Employee");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_FullnameTitle
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_FullnameTitle", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_FullnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_FullnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_FullnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_FullnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Ssncode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Ssncode", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Birthdate
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Birthdate", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_6
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_6", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Effectivedate", this.components, "");
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeetwoQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeetwoQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeethreemodelQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeethreemodelQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeefourQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeefourQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeefiveQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeefiveQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeesixQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeesixQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeesevenQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeesevenQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeeeightQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeeeightQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeenineQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeenineQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualtenQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualtenQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualelevenQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualelevenQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualtwelveQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualtwelveQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualthirteenQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingindividualthirteenQuestionId", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save5
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save5", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_CreateNew2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_CreateNew2", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollbusinesstransactiondetailsBusinesstransacti
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollbusinesstransactiondetailsBusinesstransacti", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save6
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save6", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Federal W-9 Form
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Federal W-9 Form"] ?? "Federal W-9 Form");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "txt_TypeHereToSearch", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Physician’s board certification: Evidence of current board certification by ABMS
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Physician’s board certification: Evidence of current board certification by ABMS"] ?? "Physician’s board certification: Evidence of current board certification by ABMS");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "txt_TypeHereToSearch", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage CSR Certificate
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["CSR Certificate"] ?? "CSR Certificate");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch2", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Curriculum vitae: List current position and a continuous five-year work history,
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Curriculum vitae: List current position and a continuous five-year work history,"] ?? "Curriculum vitae: List current position and a continuous five-year work history,");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch3
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch3", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Liability Insurance Declaration Page
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Liability Insurance Declaration Page"] ?? "Liability Insurance Declaration Page");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch4
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch4", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_2", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage License
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["License"] ?? "License");
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-master-row:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-table-alt-row:nth-of-type(2)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-master-row:nth-of-type(3)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-table-alt-row:nth-of-type(4)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-master-row:nth-of-type(5)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // see_element on ProviderEnrollmentAttachmentPage tbody#96017bfd-f2e7-4b79-854c-d90f2a58bf99 > tr.k-table-row.k-table-alt-row:nth-of-type(6)
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectFiles
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_btn_SelectFiles", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save2", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SaveAndContinue2", this.components);
    }
    // check on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_chk_ProviderLstmcoconsent0Ismcoconsentsigned
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentMcoConsentFormPage_chk_ProviderLstmcoconsent0Ismcoconsentsigned", this.components);
    }
    // fill on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameTitle
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameTitle", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameMiddle
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentMcoConsentFormPage_txt_ProviderLstmcoconsent0PersonnameMiddle", this.components, "");
    }
    // click on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue2
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue2", this.components);
    }
    // click on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue3
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue3", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_PrintPreview", this.components);
    }
    // see_element on ProviderEnrollmentSubmitPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-done.k-step-success:nth-of-type(14) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // see_element on ProviderEnrollmentSubmitPage span#stepPageNumber
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // see_element on ProviderEnrollmentSubmitPage div#stepper > ol.k-step-list.k-step-list-horizontal > li.k-step-current.k-step-focus:nth-of-type(15) > a.k-step-link
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // hover on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_hov_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('hover', "ProviderEnrollmentSubmitPage_hov_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Proceed
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Proceed", this.components);
    }
    // check on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_chk_ProviderAgreementLstagreementpdfinformation0Peagreementaccep
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentSubmitPage_chk_ProviderAgreementLstagreementpdfinformation0Peagreementaccep", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // check on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_chk_ProviderAgreementSignatureaccept
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentSubmitPage_chk_ProviderAgreementSignatureaccept", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_txt_ProviderAgreementTitle
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSubmitPage_txt_ProviderAgreementTitle", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_txt_ProviderAgreementLast
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSubmitPage_txt_ProviderAgreementLast", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_txt_ProviderAgreementFirst
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSubmitPage_txt_ProviderAgreementFirst", this.components, "");
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // see_element on ProviderEnrollmentSubmitPage div#modalMessagePopup > div.panel-body-modal.modal-msg-content > div.clear-n-pad:nth-of-type(1)
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_txt_ProviderAgreementVerificationcode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSubmitPage_txt_ProviderAgreementVerificationcode", this.components, "");
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_txt_ProviderAgreementVerificationcode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentSubmitPage_txt_ProviderAgreementVerificationcode", this.components, "");
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // see_element on ProviderEnrollmentSubmitPage input#Provider_Agreement_LegalName
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // see_element on ProviderEnrollmentSubmitPage input#Provider_Agreement_ServiceLocation
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_OpenPdf
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_OpenPdf", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_RequestVerificationCode
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_RequestVerificationCode", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Yes", this.components);
    }
  }

  async ApplicantCompletesFullPs01EnrollmentWizardAndIsBlockedByVerificationCodeFailureAtAgreementSubmit(data: any = {}) {
    // navigate on ProviderEnrollmentCreatePage 
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
    }
    // click on ProviderEnrollmentCreatePage Start
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "Start", this.components);
    }
    // fill on ProviderEnrollmentCreatePage Confirm Email
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Confirm Email", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsEmailaddressconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage Confirm Password
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Confirm Password", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPasswordconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_EnrollmentcreatecredentialsPasswordconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage Provider Reference
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Provider Reference", this.components, "");
    }
    // click on ProviderEnrollmentCreatePage Register
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "Register", this.components);
    }
    // click on ProviderEnrollmentCreatePage OK
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "OK", this.components);
    }
    // clickbytext on ProviderEnrollmentCreatePage Individual
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Individual"] ?? "Individual");
    }
    // clickbytext on ProviderEnrollmentCreatePage Physician
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Physician"] ?? "Physician");
    }
    // fill on ProviderEnrollmentCreatePage Last Name
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Last Name", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage First Name
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "First Name", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage Birth Date
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Birth Date", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage NPI
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "NPI", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage SSN
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "SSN", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactContactnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage Address Line 1
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Address Line 1", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage City
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "City", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage District of Columbia
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["District of Columbia"] ?? "District of Columbia");
    }
    // fill on ProviderEnrollmentCreatePage ZIP Code/ Postal Code
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ZIP Code/ Postal Code", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage Work
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["Work"] ?? "Work");
    }
    // fill on ProviderEnrollmentCreatePage Phone Number
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Phone Number", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage Email Address
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "Email Address", this.components, "");
    }
    // fill on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCreatePage_txt_ApplicantcontactEmailaddressconfirmation", this.components, "");
    }
    // clickbytext on ProviderEnrollmentCreatePage English
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["English"] ?? "English");
    }
    // clickbytext on ProviderEnrollmentCreatePage ProviderEnrollmentCreatePage_opt_ApplicantcontactEmaiOption
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.clickByText(data["ProviderEnrollmentCreatePage_opt_ApplicantcontactEmaiOption"] ?? "ProviderEnrollmentCreatePage_opt_ApplicantcontactEmaiOption");
    }
    // click on ProviderEnrollmentCreatePage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentCreatePage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Add New Specialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Add New Specialty", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 316-Family Practitioner
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["316-Family Practitioner"] ?? "316-Family Practitioner");
    }
    // check on ProviderEnrollmentSpecialitiesPage Make Primary
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('check', "Make Primary", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 207Q00000X - Family Medicine Physician
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["207Q00000X - Family Medicine Physician"] ?? "207Q00000X - Family Medicine Physician");
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Add New Specialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Add New Specialty", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 310-Allergist
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["310-Allergist"] ?? "310-Allergist");
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3"] ?? "ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 101YP1600X - Pastoral Counselor
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["101YP1600X - Pastoral Counselor"] ?? "101YP1600X - Pastoral Counselor");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5"] ?? "ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5");
    }
    // click on ProviderEnrollmentSpecialitiesPage Delete Card
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Delete Card", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Yes", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Delete
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Delete", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_CreateNew", this.components);
    }
    // check on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_chk_Isprimarylocation
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentServiceLocationPage_chk_Isprimarylocation", this.components);
    }
    // fill on ProviderEnrollmentServiceLocationPage Location Name
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Location Name", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage Last Name
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage First Name
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "First Name", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage Address Line 1
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Address Line 1", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage City
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "City", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_opt_AddressCityOption
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentServiceLocationPage_opt_AddressCityOption"] ?? "ProviderEnrollmentServiceLocationPage_opt_AddressCityOption");
    }
    // fill on ProviderEnrollmentServiceLocationPage ZIP Code/ Postal Code
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ZIP Code/ Postal Code", this.components, "");
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Travis
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Travis"] ?? "Travis");
    }
    // fill on ProviderEnrollmentServiceLocationPage Confirm Email
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Confirm Email", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_txt_Emailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentServiceLocationPage_txt_Emailaddressconfirmation", this.components, "");
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_opt_ServicelocationServiOption
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentServiceLocationPage_opt_ServicelocationServiOption"] ?? "ProviderEnrollmentServiceLocationPage_opt_ServicelocationServiOption");
    }
    // fill on ProviderEnrollmentServiceLocationPage Phone Number
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Phone Number", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage Phone Extension
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Phone Extension", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Monday
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Monday"] ?? "Monday");
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage 09:00 AM
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["09:00 AM"] ?? "09:00 AM");
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage 09:45 AM
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["09:45 AM"] ?? "09:45 AM");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save", this.components);
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage Accepting new patients
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["Accepting new patients"] ?? "Accepting new patients");
    }
    // clickbytext on ProviderEnrollmentServiceLocationPage No Restrictions
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.clickByText(data["No Restrictions"] ?? "No Restrictions");
    }
    // fill on ProviderEnrollmentServiceLocationPage What are your after-hour arrangements?
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "What are your after-hour arrangements?", this.components, "");
    }
    // fill on ProviderEnrollmentServiceLocationPage Emergency Phone Number
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('fill', "Emergency Phone Number", this.components, "");
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Edit", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage Cancel
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "Cancel", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentServiceLocationPage ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentServiceLocationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentServiceLocationPage_btn_SaveAndContinue", this.components);
    }
    // check on ProviderEnrollmentAddressesPage Same as Service Location
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('check', "Same as Service Location", this.components);
    }
    // check on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelCopycontactinformationinpayto
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentAddressesPage_chk_LocationpaytoLocationmodelCopycontactinformationinpayto", this.components);
    }
    // clickbytext on ProviderEnrollmentAddressesPage Service Location
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["Service Location"] ?? "Service Location");
    }
    // clickbytext on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_opt_AddressLine1Option2
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAddressesPage_opt_AddressLine1Option2"] ?? "ProviderEnrollmentAddressesPage_opt_AddressLine1Option2");
    }
    // clickbytext on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_opt_AddressLine1Option3
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAddressesPage_opt_AddressLine1Option3"] ?? "ProviderEnrollmentAddressesPage_opt_AddressLine1Option3");
    }
    // clickbytext on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_opt_AddressLine1Option4
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAddressesPage_opt_AddressLine1Option4"] ?? "ProviderEnrollmentAddressesPage_opt_AddressLine1Option4");
    }
    // clickbytext on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_opt_AddressLine1Option5
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAddressesPage_opt_AddressLine1Option5"] ?? "ProviderEnrollmentAddressesPage_opt_AddressLine1Option5");
    }
    // click on ProviderEnrollmentAddressesPage ProviderEnrollmentAddressesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentAddressesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAddressesPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Edit", this.components);
    }
    // fill on ProviderEnrollmentCapacitiesPage Maximum Medicaid Member Count
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('fill', "Maximum Medicaid Member Count", this.components, "");
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Edit
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Edit", this.components);
    }
    // fill on ProviderEnrollmentCapacitiesPage Maximum Medicaid Member Count
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('fill', "Maximum Medicaid Member Count", this.components, "");
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentCapacitiesPage ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentCapacitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCapacitiesPage_btn_SaveAndContinue", this.components);
    }
    // clickbytext on ProviderEnrollmentOrganizationPage ProviderEnrollmentOrganizationPage_opt_MaximummedicaidmembeOption
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentOrganizationPage_opt_MaximummedicaidmembeOption"] ?? "ProviderEnrollmentOrganizationPage_opt_MaximummedicaidmembeOption");
    }
    // clickbytext on ProviderEnrollmentOrganizationPage Sole Proprietor
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.clickByText(data["Sole Proprietor"] ?? "Sole Proprietor");
    }
    // click on ProviderEnrollmentOrganizationPage ProviderEnrollmentOrganizationPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentOrganizationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOrganizationPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentAssociationsPage ProviderEnrollmentAssociationsPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentAssociationsPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAssociationsPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage License Number
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "License Number", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage Florida
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["Florida"] ?? "Florida");
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage OTHER - OTHER
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["OTHER - OTHER"] ?? "OTHER - OTHER");
    }
    // fill on ProviderEnrollmentCredentialInformationPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage End Date
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "End Date", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage DEA Number
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "DEA Number", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentCredentialInformationPage_txt_Effectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage End Date
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "End Date", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save", this.components);
    }
    // select_radio on ProviderEnrollmentCredentialInformationPage No
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('select_radio', "No", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentCredentialInformationPage License Number
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "License Number", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage Texas
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["Texas"] ?? "Texas");
    }
    // clickbytext on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_opt_LicensenumberOption4
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentCredentialInformationPage_opt_LicensenumberOption4"] ?? "ProviderEnrollmentCredentialInformationPage_opt_LicensenumberOption4");
    }
    // fill on ProviderEnrollmentCredentialInformationPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // fill on ProviderEnrollmentCredentialInformationPage End Date
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('fill', "End Date", this.components, "");
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentCredentialInformationPage ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentCredentialInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentCredentialInformationPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_CreateNew", this.components);
    }
    // fill on ProviderEnrollmentTypeInformationPage CLIA Number
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "CLIA Number", this.components, "");
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentTypeInformationPage 2 - Waiver
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.clickByText(data["2 - Waiver"] ?? "2 - Waiver");
    }
    // fill on ProviderEnrollmentTypeInformationPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // fill on ProviderEnrollmentTypeInformationPage End Date
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('fill', "End Date", this.components, "");
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentTypeInformationPage ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentTypeInformationPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentTypeInformationPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentOtherPage Professional Liability
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.clickByText(data["Professional Liability"] ?? "Professional Liability");
    }
    // fill on ProviderEnrollmentOtherPage Name of Carrier
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "Name of Carrier", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage Policy Number
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "Policy Number", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage Coverage Amount Aggregate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "Coverage Amount Aggregate", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage Coverage Amount Per Occurrence
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "Coverage Amount Per Occurrence", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Effectivedate", this.components, "");
    }
    // fill on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_txt_Enddate
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentOtherPage_txt_Enddate", this.components, "");
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentOtherPage Add New Language
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "Add New Language", this.components);
    }
    // clickbytext on ProviderEnrollmentOtherPage Spanish
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.clickByText(data["Spanish"] ?? "Spanish");
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_Save", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage No
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "No", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage Yes
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "Yes", this.components);
    }
    // select_radio on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationClaimssignaturew
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentOtherPage_rdo_ProviderEnrollmentediinformationClaimssignaturew", this.components);
    }
    // click on ProviderEnrollmentOtherPage ProviderEnrollmentOtherPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentOtherPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentOtherPage_btn_SaveAndContinue", this.components);
    }
    // hover on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_hov_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('hover', "ProviderEnrollmentEftPage_hov_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentEftPage Print Preview
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "Print Preview", this.components);
    }
    // click on ProviderEnrollmentEftPage ProviderEnrollmentEftPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentEftPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentEftPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups1Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups1Enrollmentselfdi", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption"] ?? "ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption");
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage United States
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["United States"] ?? "United States");
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption3
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption3"] ?? "ProviderEnrollmentDisclosuresPage_opt_EnrollmentselfdiscloOption3");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save", this.components);
    }
    // fill on ProviderEnrollmentDisclosuresPage SSN
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "SSN", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage Birth Date
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "Birth Date", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity", this.components, "");
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption"] ?? "ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation", this.components, "");
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollselfdiscsubcontownershipdetailsquestiontwoS
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollselfdiscsubcontownershipdetailsquestiontwoS", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Individualownershipquestion1Id
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Individualownershipquestion1Id", this.components);
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage Managing Employee
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["Managing Employee"] ?? "Managing Employee");
    }
    // fill on ProviderEnrollmentDisclosuresPage Title
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "Title", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_FullnameLast
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_FullnameLast", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_FullnameFirst
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_FullnameFirst", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage SSN
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "SSN", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage Birth Date
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "Birth Date", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressLine1", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressCity", this.components, "");
    }
    // clickbytext on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption"] ?? "ProviderEnrollmentDisclosuresPage_opt_ManagingAddressCityOption");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_ManagingAddressPostalcode", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddress
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddress", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Emailaddressconfirmation", this.components, "");
    }
    // fill on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_txt_Effectivedate
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentDisclosuresPage_txt_Effectivedate", this.components, "");
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeetwoQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeetwoQuestionId", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeethreemodelQuestionId
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_ManagingemployeethreemodelQuestionId", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_Save", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_EnrollbusinesstransactiondetailsBusinesstransacti
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_EnrollbusinesstransactiondetailsBusinesstransacti", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage File Transfer
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["File Transfer"] ?? "File Transfer");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Federal W-9 Form
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Federal W-9 Form"] ?? "Federal W-9 Form");
    }
    // click on ProviderEnrollmentAttachmentPage Select Files...
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "Select Files...", this.components);
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_Save
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_Save", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_opt_FilesOption
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAttachmentPage_opt_FilesOption"] ?? "ProviderEnrollmentAttachmentPage_opt_FilesOption");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch", this.components, "");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Physician’s board certification: Evidence of current board certification by ABMS
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Physician’s board certification: Evidence of current board certification by ABMS"] ?? "Physician’s board certification: Evidence of current board certification by ABMS");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_opt_FilesOption2
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAttachmentPage_opt_FilesOption2"] ?? "ProviderEnrollmentAttachmentPage_opt_FilesOption2");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch", this.components, "");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage CSR Certificate
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["CSR Certificate"] ?? "CSR Certificate");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_opt_FilesOption3
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAttachmentPage_opt_FilesOption3"] ?? "ProviderEnrollmentAttachmentPage_opt_FilesOption3");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch", this.components, "");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Curriculum vitae: List current position and a continuous five-year work history,
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Curriculum vitae: List current position and a continuous five-year work history,"] ?? "Curriculum vitae: List current position and a continuous five-year work history,");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_opt_FilesOption4
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAttachmentPage_opt_FilesOption4"] ?? "ProviderEnrollmentAttachmentPage_opt_FilesOption4");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch", this.components, "");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage Liability Insurance Declaration Page
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["Liability Insurance Declaration Page"] ?? "Liability Insurance Declaration Page");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_CreateNew
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_CreateNew", this.components);
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SelectAValue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SelectAValue", this.components);
    }
    // clickbytext on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_opt_FilesOption5
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentAttachmentPage_opt_FilesOption5"] ?? "ProviderEnrollmentAttachmentPage_opt_FilesOption5");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_TypeHereToSearch", this.components, "");
    }
    // clickbytext on ProviderEnrollmentAttachmentPage License
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.clickByText(data["License"] ?? "License");
    }
    // fill on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentAttachmentPage_txt_Files", this.components, "");
    }
    // click on ProviderEnrollmentAttachmentPage ProviderEnrollmentAttachmentPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentAttachmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentAttachmentPage_btn_SaveAndContinue", this.components);
    }
    // check on ProviderEnrollmentMcoConsentFormPage I Agree
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('check', "I Agree", this.components);
    }
    // fill on ProviderEnrollmentMcoConsentFormPage Title
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "Title", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage Last Name
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage First Name
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "First Name", this.components, "");
    }
    // fill on ProviderEnrollmentMcoConsentFormPage Middle Name
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('fill', "Middle Name", this.components, "");
    }
    // click on ProviderEnrollmentMcoConsentFormPage ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentMcoConsentFormPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentMcoConsentFormPage_btn_SaveAndContinue", this.components);
    }
    // hover on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_hov_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('hover', "ProviderEnrollmentSubmitPage_hov_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_mnu_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_mnu_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentSubmitPage Proceed
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "Proceed", this.components);
    }
    // check on ProviderEnrollmentSubmitPage I Accept
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('check', "I Accept", this.components);
    }
    // check on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_chk_ProviderAgreementSignatureaccept
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentSubmitPage_chk_ProviderAgreementSignatureaccept", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage Title
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Title", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage Last Name
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage First Name
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "First Name", this.components, "");
    }
    // click on ProviderEnrollmentSubmitPage Request Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "Request Verification Code", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Okbutton", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Verification Code", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Verification Code", this.components, "");
    }
    // click on ProviderEnrollmentSubmitPage Open PDF
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "Open PDF", this.components);
    }
  }

  async DisclosuresStepBlocksProgressionWhenRequiredFormsAreIncomplete(data: any = {}) {
    // navigate on ProviderEnrollmentDisclosuresPage 
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue", this.components);
    }
    // select_radio on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('select_radio', "ProviderEnrollmentDisclosuresPage_rdo_Enrollmentselfdisclosuregroups0Enrollmentselfdi", this.components);
    }
    // click on ProviderEnrollmentDisclosuresPage ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentDisclosuresPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentDisclosuresPage_btn_SaveAndContinue", this.components);
    }
  }

  async SpecialtiesStepEnforcesPrimarySpecialtyAndEffectiveDateRulesAndRejectsDuplicates(data: any = {}) {
    // navigate on ProviderEnrollmentSpecialitiesPage 
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Add New Specialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Add New Specialty", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 316-Family Practitioner
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["316-Family Practitioner"] ?? "316-Family Practitioner");
    }
    // check on ProviderEnrollmentSpecialitiesPage Make Primary
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('check', "Make Primary", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 207Q00000X - Family Medicine Physician
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["207Q00000X - Family Medicine Physician"] ?? "207Q00000X - Family Medicine Physician");
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Add New Specialty
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Add New Specialty", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 310-Allergist
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["310-Allergist"] ?? "310-Allergist");
    }
    // fill on ProviderEnrollmentSpecialitiesPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, "");
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3"] ?? "ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption3");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage 101YP1600X - Pastoral Counselor
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["101YP1600X - Pastoral Counselor"] ?? "101YP1600X - Pastoral Counselor");
    }
    // click on ProviderEnrollmentSpecialitiesPage Save
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
    // clickbytext on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.clickByText(data["ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5"] ?? "ProviderEnrollmentSpecialitiesPage_opt_EffectivedateOption5");
    }
    // click on ProviderEnrollmentSpecialitiesPage Delete Card
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Delete Card", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Yes
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Yes", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage Delete
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "Delete", this.components);
    }
    // click on ProviderEnrollmentSpecialitiesPage ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue
    { const pageObj = this.pages.get("ProviderEnrollmentSpecialitiesPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSpecialitiesPage_btn_SaveAndContinue", this.components);
    }
  }

  async VerificationCodeGenerationFailuresBlockSubmissionOnAgreementSubmit(data: any = {}) {
    // navigate on ProviderEnrollmentSubmitPage 
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
    }
    // click on ProviderEnrollmentSubmitPage Request Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "Request Verification Code", this.components);
    }
    // click on ProviderEnrollmentSubmitPage ProviderEnrollmentSubmitPage_btn_Okbutton
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentSubmitPage_btn_Okbutton", this.components);
    }
    // fill on ProviderEnrollmentSubmitPage Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Verification Code", this.components, "");
    }
    // fill on ProviderEnrollmentSubmitPage Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentSubmitPage")!;
      await pageObj.performAction('fill', "Verification Code", this.components, "");
    }
  }

  async RawLogCoverageProviderenrollmentpage(data: any = {}) {
    // click on ProviderEnrollmentPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
    // click on ProviderEnrollmentPage Create New
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Create New", this.components);
    }
  }

  async RawLogCoverageProviderenrollmentprintpreviewprogresspage(data: any = {}) {
    // click on ProviderEnrollmentPrintPreviewProgressPage popup_closed_2
    { const pageObj = this.pages.get("ProviderEnrollmentPrintPreviewProgressPage")!;
      await pageObj.performAction('click', "popup_closed_2", this.components);
    }
    // click on ProviderEnrollmentPrintPreviewProgressPage popup_closed_3
    { const pageObj = this.pages.get("ProviderEnrollmentPrintPreviewProgressPage")!;
      await pageObj.performAction('click', "popup_closed_3", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.RecordedJourneyReplayedFromRawLog(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "PS-01_Scenario1":
        return this.RecordedJourneyReplayedFromRawLog(data);
      case "PS-01_Scenario2":
        return this.ApplicantCompletesFullPs01EnrollmentWizardAndIsBlockedByVerificationCodeFailureAtAgreementSubmit(data);
      case "PS-01_Scenario3":
        return this.DisclosuresStepBlocksProgressionWhenRequiredFormsAreIncomplete(data);
      case "PS-01_Scenario4":
        return this.SpecialtiesStepEnforcesPrimarySpecialtyAndEffectiveDateRulesAndRejectsDuplicates(data);
      case "PS-01_Scenario5":
        return this.VerificationCodeGenerationFailuresBlockSubmissionOnAgreementSubmit(data);
      case "PS-01_Scenario6":
        return this.RawLogCoverageProviderenrollmentpage(data);
      case "PS-01_Scenario7":
        return this.RawLogCoverageProviderenrollmentprintpreviewprogresspage(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
