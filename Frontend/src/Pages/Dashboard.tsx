import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { BsBank, BsJournalText } from "react-icons/bs";
import { FaCreditCard, FaEnvelope, FaUsers } from "react-icons/fa";
import { FaHandHoldingDollar } from "react-icons/fa6";
import { LuBookOpen, LuTrendingUp } from "react-icons/lu";
import { MdPostAdd } from "react-icons/md";
import { TbDatabaseImport } from "react-icons/tb";
import { getHealthStatus } from "../API/healthAPI";
import { getLedgerAccounts } from "../API/ledgerAccountAPI";
import { getAccountDetails } from "../API/accountAPI";
import { getCreditCards } from "../API/creditCardAPI";
import { getLoanDetails } from "../API/LoansAPI";
import { getInvestments } from "../API/investmentAPI";
import { getCounterParties } from "../API/counterPartyAPI";
import { getJournalEntries } from "../API/journalEntryAPI";
import { getPostings } from "../API/postingAPI";
import { getGmailTransactions } from "../API/gmailTransactionAPI";
import { getRawTransactions } from "../API/rawTransactionAPI";

type ModuleSummary = {
    ledgerAccounts: number;
    accounts: number;
    creditCards: number;
    loans: number;
    investments: number;
    counterParties: number;
    journalEntries: number;
    postings: number;
    gmailTransactions: number;
    rawTransactions: number;
};

function Dashboard() {
    const [apiHealthy, setApiHealthy] = useState<boolean | null>(null);
    const [counts, setCounts] = useState<ModuleSummary>({
        ledgerAccounts: 0,
        accounts: 0,
        creditCards: 0,
        loans: 0,
        investments: 0,
        counterParties: 0,
        journalEntries: 0,
        postings: 0,
        gmailTransactions: 0,
        rawTransactions: 0,
    });

    useEffect(() => {
        async function fetchSummary() {
            const [
                healthRes,
                laRes,
                accRes,
                ccRes,
                loanRes,
                invRes,
                cpRes,
                jeRes,
                postRes,
                gmailRes,
                rawRes,
            ] = await Promise.allSettled([
                getHealthStatus(),
                getLedgerAccounts({ page: 1, limit: 100 }),
                getAccountDetails({ page: 1, limit: 100 }),
                getCreditCards({ page: 1, limit: 100 }),
                getLoanDetails({ page: 1, limit: 100 }),
                getInvestments({ page: 1, limit: 100 }),
                getCounterParties({ page: 1, limit: 100 }),
                getJournalEntries({ page: 1, limit: 100 }),
                getPostings({ page: 1, limit: 100 }),
                getGmailTransactions({ page: 1, limit: 100 }),
                getRawTransactions({ page: 1, limit: 100 }),
            ]);

            setApiHealthy(
                healthRes.status === "fulfilled" && healthRes.value.status === "ok"
            );

            setCounts({
                ledgerAccounts:
                    laRes.status === "fulfilled" ? laRes.value.ledger_accounts?.length ?? 0 : 0,
                accounts: accRes.status === "fulfilled" ? accRes.value.accounts?.length ?? 0 : 0,
                creditCards:
                    ccRes.status === "fulfilled" ? ccRes.value.credit_cards?.length ?? 0 : 0,
                loans: loanRes.status === "fulfilled" ? loanRes.value.loans?.length ?? 0 : 0,
                investments:
                    invRes.status === "fulfilled" ? invRes.value.investments?.length ?? 0 : 0,
                counterParties:
                    cpRes.status === "fulfilled" ? cpRes.value.counter_parties?.length ?? 0 : 0,
                journalEntries:
                    jeRes.status === "fulfilled" ? jeRes.value.journal_entries?.length ?? 0 : 0,
                postings:
                    postRes.status === "fulfilled" ? postRes.value.postings?.length ?? 0 : 0,
                gmailTransactions:
                    gmailRes.status === "fulfilled"
                        ? gmailRes.value.gmail_transactions?.length ?? 0
                        : 0,
                rawTransactions:
                    rawRes.status === "fulfilled" ? rawRes.value.raw_transactions?.length ?? 0 : 0,
            });
        }

        fetchSummary();
    }, []);

    const cards = [
        {
            title: "Ledger Accounts",
            count: counts.ledgerAccounts,
            to: "/ledger-accounts",
            Icon: LuBookOpen,
            description: "Manage ledger accounts",
        },
        {
            title: "Accounts",
            count: counts.accounts,
            to: "/accounts",
            Icon: BsBank,
            description: "Manage bank accounts",
        },
        {
            title: "Credit Cards",
            count: counts.creditCards,
            to: "/credit-cards",
            Icon: FaCreditCard,
            description: "Manage credit cards",
        },
        {
            title: "Loans",
            count: counts.loans,
            to: "/loans",
            Icon: FaHandHoldingDollar,
            description: "Manage loans",
        },
        {
            title: "Investments",
            count: counts.investments,
            to: "/investments",
            Icon: LuTrendingUp,
            description: "Manage investments",
        },
        {
            title: "Counter Parties",
            count: counts.counterParties,
            to: "/counter-parties",
            Icon: FaUsers,
            description: "Manage counter parties",
        },
        {
            title: "Journal Entries",
            count: counts.journalEntries,
            to: "/journal-entries",
            Icon: BsJournalText,
            description: "Manage journal entries",
        },
        {
            title: "Postings",
            count: counts.postings,
            to: "/postings",
            Icon: MdPostAdd,
            description: "Manage ledger postings",
        },
        {
            title: "Gmail Transactions",
            count: counts.gmailTransactions,
            to: "/gmail-transactions",
            Icon: FaEnvelope,
            description: "Manage gmail transactions",
        },
        {
            title: "Raw Transactions",
            count: counts.rawTransactions,
            to: "/raw-transactions",
            Icon: TbDatabaseImport,
            description: "Manage raw transactions",
        },
    ];

    return (
        <>
            <div className="border-b border-white/10 pb-3 flex items-center justify-between">
                <div>
                    <h2 className="text-base/7 font-semibold text-white">Dashboard</h2>
                    <p className="mt-1 text-sm/6 text-gray-400">
                        Overview of your Expense Tracker modules.
                    </p>
                </div>
                {apiHealthy !== null && (
                    <span
                        className={`text-xs font-medium px-3 py-1 rounded-full border ${
                            apiHealthy
                                ? "text-green-400 border-green-500/30 bg-green-500/10"
                                : "text-red-400 border-red-500/30 bg-red-500/10"
                        }`}
                    >
                        {apiHealthy ? "API Online" : "API Offline"}
                    </span>
                )}
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mt-5">
                {cards.map(({ title, count, to, Icon, description }) => (
                    <Link
                        key={to}
                        to={to}
                        className="bg-white/5 hover:bg-white/10 transition-colors p-4 rounded-lg border border-white/10 flex items-center justify-between"
                    >
                        <div>
                            <p className="text-sm font-medium text-gray-400">{title}</p>
                            <p className="text-2xl font-semibold text-green-400 mt-1">{count}</p>
                            <p className="text-xs text-gray-400 mt-1">{description}</p>
                        </div>
                        <Icon className="text-3xl text-green-400" />
                    </Link>
                ))}
            </div>
        </>
    );
}

export default Dashboard;
