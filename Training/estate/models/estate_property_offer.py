from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

class EstateOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Offers made for real estate"
    _order = "price desc"

    price = fields.Float()
    status = fields.Selection(
        [
            ("accepted", "Accepted"),
            ("refused", "Refused"),
        ],
        copy=False,
    )

    partner_id = fields.Many2one("res.partner", string="Buyer", required=True)
    property_id = fields.Many2one(
        "real.estate",
        string="Property",
        required=True,
        ondelete="cascade",
        index=True,
    )
    property_type_id = fields.Many2one(
        "estate.property.type",
        string="Property Type",
        related="property_id.property_type_id",
        store=True,
    )

    def action_accept(self):
        for offer in self:
            if offer.property_id.state in ("sold", "canceled"):
                raise UserError(
                    _("You cannot accept an offer for a sold or canceled property.")
                )
            offer.status = "accepted"
            offer.property_id.write({
                "state": "accepted",
                "selling_price": offer.price,
            })
            (offer.property_id.offer_ids - offer).write({"status": "refused"})

    def action_refuse(self):
        for offer in self:
            offer.status = "refused"

    @api.constrains("price")
    def _check_price(self):
        for offer in self:
            if offer.price <= 0:
                raise ValidationError(_("The offer price must be strictly positive."))