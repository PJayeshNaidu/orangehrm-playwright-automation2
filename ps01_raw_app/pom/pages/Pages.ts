import { Page } from '@playwright/test';
import { HomePage } from './HomePage';
import { ProviderEnrollmentAddressesPage } from './ProviderEnrollmentAddressesPage';
import { ProviderEnrollmentAssociationsPage } from './ProviderEnrollmentAssociationsPage';
import { ProviderEnrollmentAttachmentPage } from './ProviderEnrollmentAttachmentPage';
import { ProviderEnrollmentCapacitiesPage } from './ProviderEnrollmentCapacitiesPage';
import { ProviderEnrollmentCreatePage } from './ProviderEnrollmentCreatePage';
import { ProviderEnrollmentCredentialInformationPage } from './ProviderEnrollmentCredentialInformationPage';
import { ProviderEnrollmentDisclosuresPage } from './ProviderEnrollmentDisclosuresPage';
import { ProviderEnrollmentEftPage } from './ProviderEnrollmentEftPage';
import { ProviderEnrollmentMcoConsentFormPage } from './ProviderEnrollmentMcoConsentFormPage';
import { ProviderEnrollmentOrganizationPage } from './ProviderEnrollmentOrganizationPage';
import { ProviderEnrollmentOtherPage } from './ProviderEnrollmentOtherPage';
import { ProviderEnrollmentPage } from './ProviderEnrollmentPage';
import { ProviderEnrollmentPrintPreviewProgressPage } from './ProviderEnrollmentPrintPreviewProgressPage';
import { ProviderEnrollmentServiceLocationPage } from './ProviderEnrollmentServiceLocationPage';
import { ProviderEnrollmentSpecialitiesPage } from './ProviderEnrollmentSpecialitiesPage';
import { ProviderEnrollmentSubmitPage } from './ProviderEnrollmentSubmitPage';
import { ProviderEnrollmentTypeInformationPage } from './ProviderEnrollmentTypeInformationPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "HomePage",
      "ProviderEnrollmentAddressesPage",
      "ProviderEnrollmentAssociationsPage",
      "ProviderEnrollmentAttachmentPage",
      "ProviderEnrollmentCapacitiesPage",
      "ProviderEnrollmentCreatePage",
      "ProviderEnrollmentCredentialInformationPage",
      "ProviderEnrollmentDisclosuresPage",
      "ProviderEnrollmentEftPage",
      "ProviderEnrollmentMcoConsentFormPage",
      "ProviderEnrollmentOrganizationPage",
      "ProviderEnrollmentOtherPage",
      "ProviderEnrollmentPage",
      "ProviderEnrollmentPrintPreviewProgressPage",
      "ProviderEnrollmentServiceLocationPage",
      "ProviderEnrollmentSpecialitiesPage",
      "ProviderEnrollmentSubmitPage",
      "ProviderEnrollmentTypeInformationPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "HomePage": return new HomePage(this.page);
      case "ProviderEnrollmentAddressesPage": return new ProviderEnrollmentAddressesPage(this.page);
      case "ProviderEnrollmentAssociationsPage": return new ProviderEnrollmentAssociationsPage(this.page);
      case "ProviderEnrollmentAttachmentPage": return new ProviderEnrollmentAttachmentPage(this.page);
      case "ProviderEnrollmentCapacitiesPage": return new ProviderEnrollmentCapacitiesPage(this.page);
      case "ProviderEnrollmentCreatePage": return new ProviderEnrollmentCreatePage(this.page);
      case "ProviderEnrollmentCredentialInformationPage": return new ProviderEnrollmentCredentialInformationPage(this.page);
      case "ProviderEnrollmentDisclosuresPage": return new ProviderEnrollmentDisclosuresPage(this.page);
      case "ProviderEnrollmentEftPage": return new ProviderEnrollmentEftPage(this.page);
      case "ProviderEnrollmentMcoConsentFormPage": return new ProviderEnrollmentMcoConsentFormPage(this.page);
      case "ProviderEnrollmentOrganizationPage": return new ProviderEnrollmentOrganizationPage(this.page);
      case "ProviderEnrollmentOtherPage": return new ProviderEnrollmentOtherPage(this.page);
      case "ProviderEnrollmentPage": return new ProviderEnrollmentPage(this.page);
      case "ProviderEnrollmentPrintPreviewProgressPage": return new ProviderEnrollmentPrintPreviewProgressPage(this.page);
      case "ProviderEnrollmentServiceLocationPage": return new ProviderEnrollmentServiceLocationPage(this.page);
      case "ProviderEnrollmentSpecialitiesPage": return new ProviderEnrollmentSpecialitiesPage(this.page);
      case "ProviderEnrollmentSubmitPage": return new ProviderEnrollmentSubmitPage(this.page);
      case "ProviderEnrollmentTypeInformationPage": return new ProviderEnrollmentTypeInformationPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
