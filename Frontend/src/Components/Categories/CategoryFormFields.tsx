import { type ChangeEvent } from "react"
import TextGroup from "../Forms/TextGroup"
import SelectGroup from "../Forms/SelectGroup"
import type { CategoryDetails } from "./Types"

type CategoryFormFieldsProps = {
    categoryDetails: CategoryDetails
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void
    isEditMode?: boolean
}

function CategoryFormFields({ categoryDetails, onChange, isEditMode = false }: CategoryFormFieldsProps) {
    return (
        <>
            {/* Row 1 */}
            <div className="sm:col-span-8">
                <TextGroup 
                    id="txtCategoryName"
                    name="categoryName"
                    labelName="CATEGORY NAME"
                    value={categoryDetails.categoryName}
                    placeholder="e.g. Food, Utility, Shopping"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup 
                    id="drpActiveStatus"
                    name="activeStatus"
                    labelName="STATUS"
                    value={String(categoryDetails.activeStatus)}
                    dropdownItems={{ "true": "Active", "false": "Inactive" }}
                    onChange={(e) => {
                        const val = e.target.value === "true"
                        onChange({
                            ...e,
                            target: {
                                ...e.target,
                                name: "activeStatus",
                                value: val as any
                            }
                        })
                    }}
                />
            </div>

            {/* Row 2 */}
            <div className="sm:col-span-12">
                <TextGroup 
                    id="txtDescription"
                    name="description"
                    labelName="DESCRIPTION"
                    value={categoryDetails.description || ""}
                    placeholder="Provide category description (e.g. Restaurant, groceries, food items)"
                    onChange={onChange}
                />
            </div>
        </>
    )
}

export default CategoryFormFields
