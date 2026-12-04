import { Route, Routes } from "react-router-dom";
import Navbar from "../Components/Navigation/Navbar";
import SideNavbar from "../Components/Navigation/SideNavbar";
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

function MainActivity() {
    return (
        <div className="grid sm:grid-cols-12 ">
            <div className="sm:col-span-12">
                <Navbar />
            </div>
            <div className="sm:col-span-2 h-screen bg-gray-950 p-2">
                <SideNavbar />
            </div>
            <div className="sm:col-span-10 h-screen bg-gray-800 p-2 overflow-auto">
                <Routes>
                    <Route path="/" element={<Dashboard />} />
                    <Route path="/financial-sources" element={<FinancialSources />} />
                    <Route path="/accounts" element={<Accounts />} />
                    <Route path="/credit-cards" element={<CreditCards />} />
                    <Route path="/loans" element={<Loans />} />
                    <Route path="/applications" element={<Applications />} />
                    <Route path="/transactions" element={<Transactions />} />
                    <Route path="/investments" element={<Investments />} />
                    <Route path="/expenditure" element={<Expenditure />} />
                    <Route path="/receivables" element={<Receivables />} />
                </Routes>
            </div>
        </div>
    );
}

export default MainActivity;
