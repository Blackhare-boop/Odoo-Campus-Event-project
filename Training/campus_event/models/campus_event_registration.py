from odoo import _, fields, models
from odoo.exceptions import UserError


class CampusEventRegistration(models.Model):
    _name = "campus.event.registration"
    _description = "Campus Event Registration"
    _order = "registration_date desc, id"

    event_id = fields.Many2one(
        "campus.event",
        string="Event",
        required=True,
        ondelete="cascade",
        index=True,
    )
    student_id = fields.Many2one(
        "res.partner",
        string="Student",
        required=True,
    )
    registration_date = fields.Datetime(
        string="Registered On",
        default=fields.Datetime.now,
        required=True,
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("confirmed", "Confirmed"),
            ("waitlisted", "Waitlisted"),
            ("attended", "Attended"),
            ("canceled", "Canceled"),
        ],
        required=True,
        default="draft",
        copy=False,
    )
    note = fields.Text()

    _event_student_uniq = models.Constraint(
        "UNIQUE(event_id, student_id)",
        "A student can only register once per event.",
    )

    def action_confirm(self):
        for registration in self:
            event = registration.event_id
            if event.state != "open":
                raise UserError(_("Registration is only possible for open events."))
            if registration.state in ("confirmed", "attended"):
                continue
            if event.is_full:
                registration.state = "waitlisted"
            else:
                registration.state = "confirmed"

    def action_cancel(self):
        for registration in self:
            if registration.state == "attended":
                raise UserError(_("An attended registration cannot be canceled."))
            was_confirmed = registration.state == "confirmed"
            registration.state = "canceled"
            if was_confirmed:
                registration._promote_waitlisted()

    def action_attend(self):
        for registration in self:
            if registration.state != "confirmed":
                raise UserError(_("Only confirmed registrations can be checked in."))
            registration.state = "attended"

    def _promote_waitlisted(self):
        self.ensure_one()
        event = self.event_id
        if event.state != "open" or event.is_full:
            return
        next_in_line = event.registration_ids.filtered(
            lambda registration: registration.state == "waitlisted"
        ).sorted(lambda registration: (registration.registration_date, registration.id))[:1]
        if next_in_line:
            next_in_line.state = "confirmed"
