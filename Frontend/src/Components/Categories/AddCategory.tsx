import Button from "../UI/Button"
import { useState } from "react"
import type { CategoryDetails } from "./Types"
import CategoryFormFields from "./CategoryFormFields"
import { createCategoryDetails } from "../../API/categoryAPI"
import { useAPIResponse } from "../../Context/APIResponse"

type AddCategoryProps = {
    refreshTableFunction: () => Promise<any>
}

function AddCategory({ refreshTableFunction }: AddCategoryProps) {
    const defaultCategoryDetails: CategoryDetails = {
        categoryName: "",
        description: "",
        activeStatus: true
    }

    const [categoryDetails, setCategoryDetails] = useState<CategoryDetails>(defaultCategoryDetails)
    const [isSubmitting, setIsSubmitting] = useState(false)
    const { showSuccess, showFailure } = useAPIResponse()

    const handleCreateCategory = async () => {
        if (!categoryDetails.categoryName.trim()) {
            showFailure("Category Name is required")
            return
        }

        setIsSubmitting(true)
        try {
            const dataToSubmit = {
                categoryName: categoryDetails.categoryName.trim(),
                description: categoryDetails.description?.trim() || null,
                activeStatus: categoryDetails.activeStatus
            }
            const res = await createCategoryDetails(dataToSubmit)
            showSuccess(res.message || "Category added successfully", 3000)
            setCategoryDetails(defaultCategoryDetails)
            await refreshTableFunction()
        } catch (error: any) {
            showFailure(error.message || "Failed to create category")
        } finally {
            setIsSubmitting(false)
        }
    }

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <CategoryFormFields 
                categoryDetails={categoryDetails}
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
                        setCategoryDetails(defaultCategoryDetails)
                    }} 
                    className="text-sm" 
                    disabled={isSubmitting}
                >
                    Clear
                </Button>
                <Button 
                    type="button" 
                    variant="primary" 
                    onClick={handleCreateCategory} 
                    className="text-sm" 
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Adding..." : "Add"}
                </Button>
            </div>
        </div>
    )
}

export default AddCategory
