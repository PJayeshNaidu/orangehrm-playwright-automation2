import { Pages } from '../pages/Pages';

export class LoanreqapprovalWorkflow {
  constructor(private pages: Pages) {}

  async TestScenario_1(data: any = {}) {
    // navigate on LoginPage 
    { const pageObj = this.pages.get("LoginPage");
      // navigate
    }
    // click on LoginPage ctrl_Login
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.click("ctrl_Login");
    }
    // visible on DashboardPage 
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible();
    }
    // fill on LoanApplicationPage txt_Amount
    { const pageObj = this.pages.get("LoanApplicationPage");
      await pageObj.fill("txt_Amount", data["txt_Amount"] ?? "");
    }
    // visible on LoanApplicationPage txt_LoanAmount
    { const pageObj = this.pages.get("LoanApplicationPage");
      await pageObj.expect_visible("txt_LoanAmount");
    }
    // click on LoanApplicationPage ctrl_ApplyForLoan
    { const pageObj = this.pages.get("LoanApplicationPage");
      await pageObj.click("ctrl_ApplyForLoan");
    }
    // contains_text on LoanApplicationPage 
    { const pageObj = this.pages.get("LoanApplicationPage");
      await pageObj.expect_contains("Loan request is successfully submitted");
    }
    // contains_text on LoanApplicationPage 
    { const pageObj = this.pages.get("LoanApplicationPage");
      await pageObj.expect_contains("Confirmation message is displayed");
    }
  }

  async TestScenario_2(data: any = {}) {
    // navigate on LoginPage 
    { const pageObj = this.pages.get("LoginPage");
      // navigate
    }
    // click on LoginPage ctrl_Login
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.click("ctrl_Login");
    }
    // visible on StaffDashboardPage 
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.expect_visible();
    }
    // click on StaffDashboardPage ctrl_Approve
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.click("ctrl_Approve");
    }
    // visible on DashboardPage lnk_LoanApplication
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible("lnk_LoanApplication");
    }
    // click on StaffDashboardPage ctrl_Approve
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.click("ctrl_Approve");
    }
    // visible on DashboardPage lnk_LoanApplication
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible("lnk_LoanApplication");
    }
    // click on StaffDashboardPage ctrl_Approve
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.click("ctrl_Approve");
    }
    // visible on StaffDashboardPage 
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.expect_visible();
    }
    // visible on StaffDashboardPage 
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.expect_visible();
    }
  }

  async TestScenario_3(data: any = {}) {
    // navigate on LoginPage 
    { const pageObj = this.pages.get("LoginPage");
      // navigate
    }
    // click on LoginPage ctrl_Login
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.click("ctrl_Login");
    }
    // visible on LoginPage lnk_Dashboard
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.expect_visible("lnk_Dashboard");
    }
    // click on StaffDashboardPage ctrl_Approve
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.click("ctrl_Approve");
    }
    // visible on StaffDashboardPage 
    { const pageObj = this.pages.get("StaffDashboardPage");
      await pageObj.expect_visible();
    }
  }

}
