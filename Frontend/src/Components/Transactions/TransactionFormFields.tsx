import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateTransaction } from "./Types";

type TransactionFormFieldsProps = {
    transactionDetails: CreateTransaction;
    financialSourceOptions: Record<string, string>;
    applicationOptions: Record<string, string>;
    expenditureOptions: Record<string, string>;
    idSuffix?: string;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const TRANSACTION_TYPE_OPTIONS: Record<string, string> = {
    EXPENSE: "Expense",
    INCOME: "Income",
    TRANSFER: "Transfer",
    REFUND: "Refund",
    LOAN_DISBURSEMENT: "Loan Disbursement",
    LOAN_REPAYMENT: "Loan Repayment",
    FEE: "Fee",
    INTEREST: "Interest",
};

const TRANSACTION_STATUS_OPTIONS: Record<string, string> = {
    PENDING: "Pending",
    COMPLETED: "Completed",
    SCHEDULED: "Scheduled",
    FAILED: "Failed",
    CANCELLED: "Cancelled",
    REFUNDED: "Refunded",
};

function TransactionFormFields({
    transactionDetails,
    financialSourceOptions,
    applicationOptions,
    expenditureOptions,
    idSuffix = "",
    onChange,
}: TransactionFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-4">
                <SelectGroup
                    id={`drpTransactionType${idSuffix}`}
                    name="transaction_type"
                    labelName="TRANSACTION TYPE"
                    value={transactionDetails.transaction_type}
                    dropdownItems={TRANSACTION_TYPE_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id={`drpTransactionStatus${idSuffix}`}
                    name="transaction_status"
                    labelName="TRANSACTION STATUS"
                    value={transactionDetails.transaction_status}
                    dropdownItems={TRANSACTION_STATUS_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id={`txtTransactionAmount${idSuffix}`}
                    name="transaction_amount"
                    labelName="TRANSACTION AMOUNT"
                    value={String(transactionDetails.transaction_amount || "")}
                    placeholder="Please provide transaction amount"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id={`drpTransactionFinancialSource${idSuffix}`}
                    name="financial_source_id"
                    labelName="FINANCIAL SOURCE"
                    value={transactionDetails.financial_source_id}
                    dropdownItems={financialSourceOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id={`drpTransactionApplication${idSuffix}`}
                    name="application_id"
                    labelName="APPLICATION"
                    value={transactionDetails.application_id}
                    dropdownItems={applicationOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id={`drpTransactionExpenditure${idSuffix}`}
                    name="expenditure_id"
                    labelName="EXPENDITURE"
                    value={transactionDetails.expenditure_id}
                    dropdownItems={expenditureOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-12">
                <TextGroup
                    id={`txtTransactionNote${idSuffix}`}
                    name="transaction_note"
                    labelName="TRANSACTION NOTE"
                    value={transactionDetails.transaction_note}
                    placeholder="Please provide notes for this transaction"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default TransactionFormFields;
