import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateCounterParty } from "./Types";

type CounterPartyFormFieldsProps = {
    counterPartyDetails: CreateCounterParty;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const CONTACT_TYPE_OPTIONS: Record<string, string> = {
    "": "None / Optional",
    MERCHANT: "Merchant",
    PERSON: "Person",
};

function CounterPartyFormFields({
    counterPartyDetails,
    onChange,
}: CounterPartyFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCounterPartyName"
                    name="name"
                    labelName="NAME"
                    value={counterPartyDetails.name}
                    placeholder="Raw counter party name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCounterPartyNormalizedName"
                    name="normalized_name"
                    labelName="NORMALIZED NAME"
                    value={counterPartyDetails.normalized_name}
                    placeholder="Normalized counter party name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpContactType"
                    name="contact_type"
                    labelName="CONTACT TYPE"
                    value={counterPartyDetails.contact_type || ""}
                    dropdownItems={CONTACT_TYPE_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtContactDescription"
                    name="contact_description"
                    labelName="CONTACT DESCRIPTION"
                    value={counterPartyDetails.contact_description || ""}
                    placeholder="Optional description"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default CounterPartyFormFields;
