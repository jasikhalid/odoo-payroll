from odoo import api,fields,models

class SalaryRule(models.Model):
    _name = 'salary.rule'

    name = fields.Char(string="Salary Rule")
    category = fields.Selection([('net', "NET"), ('basic', "BASIC"), ('deduction', "DEDUCTION"), ('allowance', "ALLOWANCE"), ('tax', "TAX")])
    amount_type = fields.Selection([('fixed', "Fixed"), ('rate', "Rate")])
    computation_amount = fields.Float()
    structure_id = fields.Many2one('hr.payroll.structure.type')


