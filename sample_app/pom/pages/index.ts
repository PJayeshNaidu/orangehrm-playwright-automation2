import { LoginPage } from "./LoginPage";
import { DashboardPage } from "./DashboardPage";
import { TransferPage } from "./TransferPage";
import { TransactionsPage } from "./TransactionsPage";
import { StaffDashboardPage } from "./StaffDashboardPage";
import { LoanApplicationPage } from "./LoanApplicationPage";

/**
 * This registry is referenced by: steps_from_gherkin (Option A)
 */
export const Pages: Record<string, any> = {
  LoginPage,
  DashboardPage,
  TransferPage,
  TransactionsPage,
  StaffDashboardPage,
  LoanApplicationPage,
};