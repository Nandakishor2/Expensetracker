import { useEffect, useState, useCallback } from "react"
import ListCategories from "../Components/Categories/ListCategories"
import type { CategoryDetails } from "../Components/Categories/Types"
import { getCategoryDetails, deleteCategoryDetails } from "../API/categoryAPI"
import AddCategory from "../Components/Categories/AddCategory"
import UpdateCategory from "../Components/Categories/UpdateCategory"
import { useAPIResponse } from "../Context/APIResponse"
import TextGroup from "../Components/Forms/TextGroup"
import SelectGroup from "../Components/Forms/SelectGroup"
import Button from "../Components/UI/Button"

function Categories() {
    const [categoryList, setCategoryList] = useState<CategoryDetails[]>([])
    const [selectedCategory, setSelectedCategory] = useState<CategoryDetails | null>(null)
    const { showSuccess, showFailure } = useAPIResponse()

    const [filters, setFilters] = useState({
        activeStatus: undefined as boolean | undefined,
        categoryName: ""
    })

    const refreshCategoriesTable = useCallback(async (currentFilters?: typeof filters) => {
        try {
            const activeFilters: any = {}
            const f = currentFilters || filters
            if (f.activeStatus !== undefined) activeFilters.activeStatus = f.activeStatus
            if (f.categoryName.trim()) activeFilters.categoryName = f.categoryName.trim()

            const responseData = await getCategoryDetails(activeFilters)
            setCategoryList(responseData.categoryList || [])
            setSelectedCategory(null)
        } catch (error: any) {
            showFailure(error.message || "Categories could not be fetched")
            setCategoryList([])
        }
    }, [showFailure, filters])

    const deleteCategory = useCallback(async (categoryID: string) => {
        try {
            const responseData = await deleteCategoryDetails(categoryID)
            showSuccess(responseData.message || "Category deleted successfully", 3000)
            refreshCategoriesTable()
        } catch (error: any) {
            showFailure(error.message || "Category could not be deleted")
        }
    }, [refreshCategoriesTable, showSuccess, showFailure])

    useEffect(() => {
        refreshCategoriesTable()
    }, [refreshCategoriesTable])

    return (
        <>
            <div className="border-b border-white/10 pb-3">
                <h2 className="text-base/7 font-semibold text-white">Categories</h2>
                <p className="mt-1 text-sm/6 text-gray-400">Find, Create, Update, or Delete transaction categories from here.</p>
            </div>

            {
                selectedCategory != null ? (
                    <UpdateCategory existingCategoryDetails={selectedCategory} refreshTableFunction={refreshCategoriesTable} />
                ) : (
                    <AddCategory refreshTableFunction={refreshCategoriesTable} />
                )
            }

            <div className="bg-white/5 p-4 rounded-lg my-4 border border-white/10">
                <h3 className="text-sm font-semibold text-white mb-3">Filters</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <TextGroup 
                        id="filterCategoryName"
                        name="categoryName"
                        labelName="CATEGORY NAME"
                        value={filters.categoryName}
                        placeholder="Filter by category name (e.g. Food, Utility)"
                        onChange={(e) => setFilters(prev => ({ ...prev, categoryName: e.target.value }))}
                    />
                    <SelectGroup 
                        id="filterActiveStatus"
                        name="activeStatus"
                        labelName="ACTIVE STATUS"
                        value={filters.activeStatus === undefined ? "all" : String(filters.activeStatus)}
                        dropdownItems={{ "all": "All", "true": "Active", "false": "Inactive" }}
                        onChange={(e) => {
                            const val = e.target.value === "all" ? undefined : e.target.value === "true"
                            setFilters(prev => ({ ...prev, activeStatus: val }))
                        }}
                    />
                </div>
                <div className="flex gap-2 justify-end mt-3">
                    <Button 
                        variant="ghost" 
                        className="text-sm" 
                        onClick={() => {
                            const cleared = { activeStatus: undefined, categoryName: "" }
                            setFilters(cleared)
                            refreshCategoriesTable(cleared)
                        }}
                    >
                        Reset
                    </Button>
                    <Button 
                        variant="secondary" 
                        className="text-sm" 
                        onClick={() => refreshCategoriesTable(filters)}
                    >
                        Search
                    </Button>
                </div>
            </div>

            <hr className="mt-2 mb-2" />
            
            <ListCategories 
                categoryList={categoryList} 
                onEditCategory={(category) => {
                    setSelectedCategory(category)
                }}
                onDeleteCategory={deleteCategory}
            />
        </>
    )
}

export default Categories
