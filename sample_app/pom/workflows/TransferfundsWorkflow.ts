import { Pages } from '../pages/Pages';

export class TransferfundsWorkflow {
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
    // click on DashboardPage lnk_Transfer
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.click("lnk_Transfer");
    }
    // visible on DashboardPage lnk_Transfer
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible("lnk_Transfer");
    }
    // fill on TransferPage txt_ReceiverId
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.fill("txt_ReceiverId", data["txt_ReceiverId"] ?? "");
    }
    // error_message on TransferPage txt_ReceiverId
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible("txt_ReceiverId");
    }
    // fill on TransferPage txt_Amount
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.fill("txt_Amount", data["txt_Amount"] ?? "");
    }
    // error_message on TransferPage txt_Amount
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible("txt_Amount");
    }
    // click on TransferPage lnk_Transfer
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.click("lnk_Transfer");
    }
    // visible on TransferPage 
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible();
    }
    // click on TransactionsPage lnk_Transactions
    { const pageObj = this.pages.get("TransactionsPage");
      await pageObj.click("lnk_Transactions");
    }
    // visible on TransferPage txt_Amount
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible("txt_Amount");
    }
    // click on TransactionsPage ctrl_Logout
    { const pageObj = this.pages.get("TransactionsPage");
      await pageObj.click("ctrl_Logout");
    }
    // visible on LoginPage 
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.expect_visible();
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
    // visible on DashboardPage 
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible();
    }
    // click on DashboardPage lnk_Transfer
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.click("lnk_Transfer");
    }
    // visible on DashboardPage lnk_Transfer
    { const pageObj = this.pages.get("DashboardPage");
      await pageObj.expect_visible("lnk_Transfer");
    }
    // fill on TransferPage txt_ReceiverId
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.fill("txt_ReceiverId", data["txt_ReceiverId"] ?? "");
    }
    // error_message on TransferPage txt_ReceiverId
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible("txt_ReceiverId");
    }
    // click on TransferPage lnk_Transfer
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.click("lnk_Transfer");
    }
    // visible on TransferPage 
    { const pageObj = this.pages.get("TransferPage");
      await pageObj.expect_visible();
    }
    // click on TransactionsPage ctrl_Logout
    { const pageObj = this.pages.get("TransactionsPage");
      await pageObj.click("ctrl_Logout");
    }
    // visible on LoginPage 
    { const pageObj = this.pages.get("LoginPage");
      await pageObj.expect_visible();
    }
  }

}
