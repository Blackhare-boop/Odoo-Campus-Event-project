from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class RealEstate(models.Model):
    _name = "real.estate"
    _description = "Real Estate Property"

    active = fields.Boolean(default=True)
    name = fields.Char(default="House", required=True)
    state = fields.Selection(
        [
            ("new", "New"),
            ("received", "Received"),
            ("accepted", "Offer Accepted"),
            ("sold", "Sold"),
            ("canceled", "Canceled"),
        ],
        required=True,
        copy=False,
        default="new",
    )
    postcode = fields.Char()
    date_availability = fields.Date(default=fields.Date.today)
    expected_price = fields.Float()
    best_price = fields.Float(
        string="Best Price",
        compute="_compute_best_price",
    )
    selling_price = fields.Float()
    price = fields.Float()
    living_area = fields.Float(string="Living Area (sqm)")
    garden_area = fields.Float(string="Garden Area (sqm)")
    total_area = fields.Float(
        string="Total Area (sqm)",
        compute="_compute_total_area",
    )

    property_type_id = fields.Many2one(
        "estate.property.type",
        string="Property Type",
        ondelete="set null",
    )

    offer_ids = fields.One2many(
        "estate.property.offer",
        "property_id",
        string="Offers",
    )

    tag_ids = fields.Many2many(
        "estate.property.tag",
        string="Tags",
    )

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for record in self:
            record.best_price = max(record.offer_ids.mapped("price"), default=0)

    def action_sold(self):
        for record in self:
            if record.state == "canceled":
                raise UserError(_("A canceled property cannot be sold."))
            record.state = "sold"

    def action_cancel(self):
        for record in self:
            if record.state == "sold":
                raise UserError(_("A sold property cannot be canceled."))
            record.state = "canceled"

    @api.constrains("selling_price", "expected_price")
    def _check_selling_price(self):
        for record in self:
            if record.selling_price and record.selling_price < 0.8 * record.expected_price:
                raise ValidationError(
                    _("The selling price must be at least 80% of the expected price.")
                )