import type { ChangeEvent } from "react";
import TextGroup from "../Forms/TextGroup";
import type { CreateTransactionApplication } from "./Types";

type ApplicationFormFieldsProps = {
    applicationDetails: CreateTransactionApplication;
    onChange: (e: ChangeEvent<HTMLInputElement>) => void;
};

function ApplicationFormFields({ applicationDetails, onChange }: ApplicationFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtAppName"
                    name="app_name"
                    labelName="APP NAME"
                    value={applicationDetails.app_name}
                    placeholder="Please provide application name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-8"></div>
        </>
    );
}

export default ApplicationFormFields;
