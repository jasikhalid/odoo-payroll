from odoo import fields,models

class HrPayrollStructureType(models.Model):
    _inherit = 'hr.payroll.structure.type'

    rule_ids = fields.Many2many('salary.rule',string='Rules')