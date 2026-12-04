import { BrowserRouter, Route, Routes } from "react-router-dom";
import MainActivity from "../Layouts/MainActivity";
import Dashboard from "../Pages/Dashboard";
import FinancialSources from "../Pages/FinancialSources";
import Accounts from "../Pages/Accounts";
import CreditCards from "../Pages/CreditCards";
import Loans from "../Pages/Loans";
import Applications from "../Pages/Applications";
import Transactions from "../Pages/Transactions";
import Investments from "../Pages/Investments";
import Expenditure from "../Pages/Expenditure";
import Receivables from "../Pages/Receivables";

function AppRoutes() {
    return (
        <BrowserRouter>
            <Routes>
                <Route element={<MainActivity />}>
                    <Route element={<Dashboard />} path="/" />
                    <Route element={<FinancialSources />} path="/financial-sources" />
                    <Route element={<Accounts />} path="/accounts" />
                    <Route element={<CreditCards />} path="/credit-cards" />
                    <Route element={<Loans />} path="/loans" />
                    <Route element={<Applications />} path="/applications" />
                    <Route element={<Transactions />} path="/transactions" />
                    <Route element={<Investments />} path="/investments" />
                    <Route element={<Expenditure />} path="/expenditure" />
                    <Route element={<Receivables />} path="/receivables" />
                </Route>
            </Routes>
        </BrowserRouter>
    );
}

export default AppRoutes;
