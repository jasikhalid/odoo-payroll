from odoo import models,fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    salary_rule_ids = fields.Many2many('salary.rule')

