from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class CampusEvent(models.Model):
    _name = "campus.event"
    _description = "Campus Event"
    _order = "date_start desc"

    name = fields.Char(required=True)
    club_id = fields.Many2one("campus.club", string="Club", required=True)
    tag_ids = fields.Many2many("campus.event.tag", string="Tags")
    date_start = fields.Datetime(string="Start Time", required=True)
    date_end = fields.Datetime(string="End Time", required=True)
    location = fields.Char()
    capacity = fields.Integer(default=50, required=True)
    description = fields.Text()
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("open", "Open"),
            ("closed", "Closed"),
            ("done", "Done"),
            ("canceled", "Canceled"),
        ],
        required=True,
        copy=False,
        default="draft",
    )
    registration_ids = fields.One2many(
        "campus.event.registration",
        "event_id",
        string="Registrations",
    )
    seats_taken = fields.Integer(
        string="Seats Taken",
        compute="_compute_seats",
        store=True,
    )
    seats_left = fields.Integer(
        string="Seats Left",
        compute="_compute_seats",
        store=True,
    )
    is_full = fields.Boolean(
        string="Full",
        compute="_compute_seats",
        store=True,
    )
    attendance_rate = fields.Float(
        string="Attendance Rate (%)",
        compute="_compute_attendance_rate",
    )

    @api.depends("capacity", "registration_ids.state")
    def _compute_seats(self):
        for event in self:
            taken = len(event.registration_ids.filtered(
                lambda registration: registration.state in ("confirmed", "attended")
            ))
            event.seats_taken = taken
            event.seats_left = max(event.capacity - taken, 0)
            event.is_full = event.seats_left <= 0

    @api.depends("registration_ids.state")
    def _compute_attendance_rate(self):
        for event in self:
            registered = event.registration_ids.filtered(
                lambda registration: registration.state in ("confirmed", "attended")
            )
            attended = registered.filtered(
                lambda registration: registration.state == "attended"
            )
            event.attendance_rate = 100.0 * len(attended) / len(registered) if registered else 0.0

    def action_open(self):
        for event in self:
            if event.state != "draft":
                raise UserError(_("Only draft events can be opened for registration."))
            if event.capacity <= 0:
                raise UserError(_("The capacity must be greater than zero."))
            event.state = "open"

    def action_close(self):
        for event in self:
            if event.state != "open":
                raise UserError(_("Only open events can be closed."))
            event.state = "closed"

    def action_done(self):
        for event in self:
            if event.state not in ("open", "closed"):
                raise UserError(_("Only open or closed events can be marked as done."))
            event.state = "done"

    def action_cancel(self):
        for event in self:
            if event.state in ("done", "canceled"):
                raise UserError(_("A done or canceled event cannot be canceled."))
            event.state = "canceled"

    @api.constrains("capacity")
    def _check_capacity(self):
        for event in self:
            if event.capacity <= 0:
                raise ValidationError(_("The capacity must be greater than zero."))

    @api.constrains("date_start", "date_end")
    def _check_dates(self):
        for event in self:
            if event.date_start and event.date_end and event.date_end < event.date_start:
                raise ValidationError(_("The end time must be after the start time."))
