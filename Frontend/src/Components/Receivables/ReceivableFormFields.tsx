import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateReceivable } from "./Types";

type ReceivableFormFieldsProps = {
    receivableDetails: CreateReceivable;
    expenditureOptions: Record<string, string>;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const RECEIVABLE_STATUS_OPTIONS: Record<string, string> = {
    OPEN: "Open",
    PARTIALLY_SETTLED: "Partially Settled",
    SETTLED: "Settled",
    WRITTEN_OFF: "Written Off",
};

function ReceivableFormFields({
    receivableDetails,
    expenditureOptions,
    onChange,
}: ReceivableFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtPersonName"
                    name="person_name"
                    labelName="PERSON NAME"
                    value={receivableDetails.person_name}
                    placeholder="Please provide person name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtPrincipleAmount"
                    name="principle_amount"
                    labelName="PRINCIPLE AMOUNT"
                    value={String(receivableDetails.principle_amount || "")}
                    placeholder="Please provide principle amount"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtDueDate"
                    name="due_date"
                    labelName="DUE DATE"
                    value={receivableDetails.due_date || ""}
                    type="date"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpReceivableStatus"
                    name="recievable_status"
                    labelName="RECEIVABLE STATUS"
                    value={receivableDetails.recievable_status}
                    dropdownItems={RECEIVABLE_STATUS_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpReceivableExpenditure"
                    name="expenditure_id"
                    labelName="EXPENDITURE"
                    value={receivableDetails.expenditure_id}
                    dropdownItems={expenditureOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4"></div>
        </>
    );
}

export default ReceivableFormFields;
