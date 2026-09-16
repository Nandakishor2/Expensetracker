from Models.Audit import AuditFields
from Models.Categories import Category

class CategorySchema(Category, AuditFields):
    pass
