import { Route, Routes } from "react-router-dom";
import Navbar from "../Components/Navigation/Navbar";
import SideNavbar from "../Components/Navigation/SideNavbar";
import Dashboard from "../Pages/Dashboard";
import LedgerAccounts from "../Pages/LedgerAccounts";
import Accounts from "../Pages/Accounts";
import CreditCards from "../Pages/CreditCards";
import Loans from "../Pages/Loans";
import Investments from "../Pages/Investments";
import CounterParties from "../Pages/CounterParties";
import JournalEntries from "../Pages/JournalEntries";
import Postings from "../Pages/Postings";
import GmailTransactions from "../Pages/GmailTransactions";
import RawTransactions from "../Pages/RawTransactions";
import JournalCanvas from "../Components/TransactionCanvas/JournalCanvas";

function MainActivity() {
    return (
        <div className="grid sm:grid-cols-12 ">
            <div className="sm:col-span-12">
                <Navbar />
            </div>
            <div className="sm:col-span-2 h-screen bg-gray-950 p-2 overflow-auto">
                <SideNavbar />
            </div>
            <div className="sm:col-span-10 h-screen bg-gray-800 p-2 overflow-auto">
                <Routes>
                    <Route path="/" element={<Dashboard />} />
                    <Route path="/transaction-canvas" element={<JournalCanvas />} />
                    <Route path="/ledger-accounts" element={<LedgerAccounts />} />
                    <Route path="/accounts" element={<Accounts />} />
                    <Route path="/credit-cards" element={<CreditCards />} />
                    <Route path="/loans" element={<Loans />} />
                    <Route path="/investments" element={<Investments />} />
                    <Route path="/counter-parties" element={<CounterParties />} />
                    <Route path="/journal-entries" element={<JournalEntries />} />
                    <Route path="/postings" element={<Postings />} />
                    <Route path="/gmail-transactions" element={<GmailTransactions />} />
                    <Route path="/raw-transactions" element={<RawTransactions />} />
                </Routes>
            </div>
        </div>
    );
}

export default MainActivity;
