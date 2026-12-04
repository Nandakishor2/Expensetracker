import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { BsBank } from "react-icons/bs";
import { FaCreditCard, FaHandHoldingUsd, FaReceipt } from "react-icons/fa";
import { FaHandHoldingDollar } from "react-icons/fa6";
import { LuTrendingUp, LuWallet } from "react-icons/lu";
import { MdApps } from "react-icons/md";
import { TbTransactionRupee } from "react-icons/tb";
import { getFinancialSources } from "../API/financialSourceAPI";
import { getAccountDetails } from "../API/accountAPI";
import { getCreditCards } from "../API/creditCardAPI";
import { getLoanDetails } from "../API/LoansAPI";
import { getApplications } from "../API/applicationAPI";
import { getTransactions } from "../API/transactionAPI";
import { getInvestments } from "../API/investmentAPI";
import { getExpenditures } from "../API/expenditureAPI";
import { getReceivables } from "../API/receivableAPI";

type ModuleSummary = {
    financialSources: number;
    accounts: number;
    creditCards: number;
    loans: number;
    applications: number;
    transactions: number;
    investments: number;
    expenditures: number;
    receivables: number;
};

function Dashboard() {
    const [counts, setCounts] = useState<ModuleSummary>({
        financialSources: 0,
        accounts: 0,
        creditCards: 0,
        loans: 0,
        applications: 0,
        transactions: 0,
        investments: 0,
        expenditures: 0,
        receivables: 0,
    });

    useEffect(() => {
        async function fetchSummary() {
            const [fsRes, accRes, ccRes, loanRes, appRes, txnRes, invRes, expRes, recRes] =
                await Promise.allSettled([
                    getFinancialSources({ page: 1, limit: 100 }),
                    getAccountDetails({ page: 1, limit: 100 }),
                    getCreditCards({ page: 1, limit: 100 }),
                    getLoanDetails({ page: 1, limit: 100 }),
                    getApplications({ page: 1, limit: 100 }),
                    getTransactions({ page: 1, limit: 100 }),
                    getInvestments({ page: 1, limit: 100 }),
                    getExpenditures({ page: 1, limit: 100 }),
                    getReceivables({ page: 1, limit: 100 }),
                ]);

            setCounts({
                financialSources:
                    fsRes.status === "fulfilled" ? fsRes.value.financial_sources?.length ?? 0 : 0,
                accounts: accRes.status === "fulfilled" ? accRes.value.accounts?.length ?? 0 : 0,
                creditCards:
                    ccRes.status === "fulfilled" ? ccRes.value.credit_cards?.length ?? 0 : 0,
                loans: loanRes.status === "fulfilled" ? loanRes.value.loans?.length ?? 0 : 0,
                applications:
                    appRes.status === "fulfilled"
                        ? appRes.value.transaction_applications?.length ?? 0
                        : 0,
                transactions:
                    txnRes.status === "fulfilled" ? txnRes.value.transactions?.length ?? 0 : 0,
                investments:
                    invRes.status === "fulfilled" ? invRes.value.investments?.length ?? 0 : 0,
                expenditures:
                    expRes.status === "fulfilled" ? expRes.value.expenditures?.length ?? 0 : 0,
                receivables:
                    recRes.status === "fulfilled" ? recRes.value.receivables?.length ?? 0 : 0,
            });
        }

        fetchSummary();
    }, []);

    const cards = [
        {
            title: "Financial Sources",
            count: counts.financialSources,
            to: "/financial-sources",
            Icon: LuWallet,
            description: "Manage financial sources",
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
            title: "Applications",
            count: counts.applications,
            to: "/applications",
            Icon: MdApps,
            description: "Manage transaction applications",
        },
        {
            title: "Transactions",
            count: counts.transactions,
            to: "/transactions",
            Icon: TbTransactionRupee,
            description: "Manage transactions",
        },
        {
            title: "Investments",
            count: counts.investments,
            to: "/investments",
            Icon: LuTrendingUp,
            description: "Manage investments",
        },
        {
            title: "Expenditure",
            count: counts.expenditures,
            to: "/expenditure",
            Icon: FaReceipt,
            description: "Manage expenditure targets",
        },
        {
            title: "Receivables",
            count: counts.receivables,
            to: "/receivables",
            Icon: FaHandHoldingUsd,
            description: "Manage receivables",
        },
    ];

    return (
        <>
            <div className="border-b border-white/10 pb-3">
                <h2 className="text-base/7 font-semibold text-white">Dashboard</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Overview of your Expense Tracker modules.
                </p>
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
