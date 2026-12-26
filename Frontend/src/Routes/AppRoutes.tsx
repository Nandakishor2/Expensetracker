import { BrowserRouter, Route, Routes } from "react-router-dom";
import MainActivity from "../Layouts/MainActivity";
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

function AppRoutes() {
    return (
        <BrowserRouter>
            <Routes>
                <Route element={<MainActivity />}>
                    <Route element={<Dashboard />} path="/" />
                    <Route element={<LedgerAccounts />} path="/ledger-accounts" />
                    <Route element={<Accounts />} path="/accounts" />
                    <Route element={<CreditCards />} path="/credit-cards" />
                    <Route element={<Loans />} path="/loans" />
                    <Route element={<Investments />} path="/investments" />
                    <Route element={<CounterParties />} path="/counter-parties" />
                    <Route element={<JournalEntries />} path="/journal-entries" />
                    <Route element={<Postings />} path="/postings" />
                    <Route element={<GmailTransactions />} path="/gmail-transactions" />
                    <Route element={<RawTransactions />} path="/raw-transactions" />
                </Route>
            </Routes>
        </BrowserRouter>
    );
}

export default AppRoutes;
