from odoo import fields, models


class CampusEventTag(models.Model):
    _name = "campus.event.tag"
    _description = "Campus Event Tag"
    _order = "name"

    name = fields.Char(required=True)

    _name_uniq = models.Constraint(
        "UNIQUE(name)",
        "Event tag name must be unique.",
    )
