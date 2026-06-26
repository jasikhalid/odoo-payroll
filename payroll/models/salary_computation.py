from odoo import api,fields,models

class SalaryComputation(models.Model):
    _name = 'salary.computation'

    rules_id = fields.Many2one('salary.rule')
    payslip = fields.Many2one('hr.payslip')
    rate = fields.Float()
    amount = fields.Float()
    category = fields.Char()
    type = fields.Char()
