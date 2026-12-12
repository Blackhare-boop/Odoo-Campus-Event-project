from odoo import fields, models


class CampusClub(models.Model):
    _name = "campus.club"
    _description = "Campus Club"
    _order = "name"

    name = fields.Char(required=True)
    description = fields.Text()
    active = fields.Boolean(default=True)
    event_ids = fields.One2many("campus.event", "club_id", string="Events")

    _name_uniq = models.Constraint(
        "UNIQUE(name)",
        "Club name must be unique.",
    )
