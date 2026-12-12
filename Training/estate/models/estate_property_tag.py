from odoo import fields, models

class PropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Real Estate Property Tag"
    _order = "name"

    name = fields.Char(required=True)

    _name_uniq = models.Constraint(
        "UNIQUE(name)",
        "Tag name must be unique.",
    )