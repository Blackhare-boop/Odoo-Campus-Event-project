from odoo import fields, models

class PropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Estate Property Type"
    _order = "name"

    name = fields.Char(string="Name", required=True)

    _name_uniq = models.Constraint(
        "UNIQUE(name)",
        "Property type name must be unique.",
    )