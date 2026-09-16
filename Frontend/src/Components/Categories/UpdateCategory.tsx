import Button from "../UI/Button"
import { useState, useEffect } from "react"
import type { CategoryDetails } from "./Types"
import CategoryFormFields from "./CategoryFormFields"
import { updateCategoryDetails } from "../../API/categoryAPI"
import { useAPIResponse } from "../../Context/APIResponse"

type CategoryUpdateProps = {
    existingCategoryDetails: CategoryDetails
    refreshTableFunction: () => Promise<any>
}

function UpdateCategory({ existingCategoryDetails, refreshTableFunction }: CategoryUpdateProps) {
    const [categoryDetails, setCategoryDetails] = useState<CategoryDetails>({
        ...existingCategoryDetails
    })
    const [isSubmitting, setIsSubmitting] = useState(false)
    const { showSuccess, showFailure } = useAPIResponse()

    useEffect(() => {
        setCategoryDetails({
            ...existingCategoryDetails
        })
    }, [existingCategoryDetails])

    async function funcUpdateCategoryDetails() {
        if (!categoryDetails.categoryName.trim()) {
            showFailure("Category Name is required")
            return
        }

        if (!categoryDetails.categoryID) {
            showFailure("Invalid Category ID")
            return
        }

        setIsSubmitting(true)
        try {
            const dataToSubmit = {
                categoryName: categoryDetails.categoryName.trim(),
                description: categoryDetails.description?.trim() || null,
                activeStatus: categoryDetails.activeStatus
            }
            const res = await updateCategoryDetails(categoryDetails.categoryID, dataToSubmit)
            showSuccess(res.message || "Category updated successfully", 3000)
            await refreshTableFunction()
        } catch (error: any) {
            showFailure(error.message || "Failed to update category details")
        } finally {
            setIsSubmitting(false)
        }
    }

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <CategoryFormFields 
                categoryDetails={categoryDetails}
                isEditMode={true}
                onChange={(e) => {
                    const { name, value } = e.target
                    setCategoryDetails((prev) => ({ ...prev, [name]: value }))
                }} 
            />

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button 
                    type="button" 
                    variant="ghost" 
                    onClick={() => {
                        setCategoryDetails({
                            ...existingCategoryDetails
                        })
                    }} 
                    className="text-sm" 
                    disabled={isSubmitting}
                >
                    Reset
                </Button>
                <Button 
                    type="button" 
                    variant="primary" 
                    onClick={funcUpdateCategoryDetails} 
                    className="text-sm" 
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Updating..." : "Update"}
                </Button>
            </div>
        </div>
    )
}

export default UpdateCategory
