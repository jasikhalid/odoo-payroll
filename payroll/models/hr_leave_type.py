from odoo import api,fields,models

class HrLeaveType(models.Model):
    _inherit = 'hr.leave.type'

    is_paid_timeoff = fields.Boolean()
