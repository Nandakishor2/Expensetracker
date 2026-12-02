import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateTransaction } from "./Types";

type TransactionFormFieldsProps = {
    transactionDetails: CreateTransaction;
    financialSourceOptions: Record<string, string>;
    applicationOptions: Record<string, string>;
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

function TransactionFormFields({
    transactionDetails,
    financialSourceOptions,
    applicationOptions,
    idSuffix = "",
    onChange,
}: TransactionFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <SelectGroup
                    id={`drpTransactionType${idSuffix}`}
                    name="transaction_type"
                    labelName="TRANSACTION TYPE"
                    value={transactionDetails.transaction_type}
                    dropdownItems={TRANSACTION_TYPE_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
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
            <div className="sm:col-span-3">
                <SelectGroup
                    id={`drpTransactionFinancialSource${idSuffix}`}
                    name="financial_source_id"
                    labelName="FINANCIAL SOURCE"
                    value={transactionDetails.financial_source_id}
                    dropdownItems={financialSourceOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id={`drpTransactionApplication${idSuffix}`}
                    name="application_id"
                    labelName="APPLICATION"
                    value={transactionDetails.application_id}
                    dropdownItems={applicationOptions}
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default TransactionFormFields;
