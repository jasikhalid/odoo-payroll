from odoo import fields,models,api

class SalaryComputationTime(models.Model):
    _name = 'salary.computation.time'

    # rule_ids = fields.Many2many('salary.rule')
    payslip = fields.Many2one('hr.payslip')
    employee_id = fields.Many2one('hr.employee')
    # attendance = fields.Many2many('hr.attendance')
    type = fields.Char()
    worked_hours = fields.Integer()
    total_salary = fields.Float(string='Salary',compute='_compute_salary')

    @api.depends('worked_hours')
    def _compute_salary(self):
        for rec in self:
            if rec.employee_id.wage > 0:
                wage = rec.employee_id.wage
                week_hours = rec.employee_id.structure_type_id.default_resource_calendar_id.hours_per_week
                hour_wage = wage/(week_hours*4)
                print(hour_wage  * rec.worked_hours)

                rec.total_salary = hour_wage * rec.worked_hours
            else:
                rec.total_salary = 0



