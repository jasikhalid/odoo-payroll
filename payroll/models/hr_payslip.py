from odoo import fields,models,api
from odoo.exceptions import UserError

class HrPayslip(models.Model):
    _name = 'hr.payslip'

    emp_id = fields.Many2one('hr.employee',string='Employee')
    period_start = fields.Datetime(string='Period')
    period_end = fields.Datetime()
    salary_computation_time_ids = fields.One2many('salary.computation.time','payslip',string='Salary')
    salary_computation_ids = fields.One2many('salary.computation','payslip',string='Salary')


    @api.onchange('emp_id')
    def compute_salary(self):
        attendance = self.env['hr.attendance'].search([('employee_id','=',self.emp_id),('check_in','>',self.period_start),('check_out','<',self.period_end)])
        leaves = self.env['hr.leave'].search([('employee_id','=',self.emp_id),('request_date_from','>',self.period_start),('request_date_to','<',self.period_end),('state','=','validate'),('holiday_status_id.is_paid_timeoff','=',True)])
        print(leaves)
        if self.emp_id:
            if not self.emp_id.contract_date_start:
                raise UserError("No running Contract")
            self.update({
                'salary_computation_time_ids': [(fields.Command.clear())]
            })
            self.update({
                'salary_computation_ids': [(fields.Command.clear())]
            })
            for rec in self:
                to_compute = {
                    'type':'Worked Hours',
                    'employee_id': rec.emp_id,
                    'worked_hours': sum(attendance.mapped('worked_hours')),
                    'payslip':rec.id,
                }
                self.update({
                    'salary_computation_time_ids': [(fields.Command.create(to_compute))]
                })
                if leaves:
                    self.update({
                        'salary_computation_time_ids': [(fields.Command.create({
                            'type': 'Paid leaves Hours',
                            'worked_hours': sum(leaves.mapped('number_of_days'))*8,
                            'employee_id': rec.emp_id,
                            'payslip': rec.id,
                        }))]
                    })
                for reco in rec.emp_id.structure_type_id.rule_ids:
                    amount = 0
                    if reco.amount_type == 'fixed':
                        if reco.category == 'deduction' or reco.category == 'tax':
                            amount = - reco.computation_amount
                        else:
                            amount = reco.computation_amount
                    else:
                        computation_amount = reco.computation_amount
                        week_hours = rec.emp_id.structure_type_id.default_resource_calendar_id.hours_per_week
                        hour_wage = rec.emp_id.wage / (week_hours * 4)
                        total_salary = hour_wage * sum(rec.salary_computation_time_ids.mapped('worked_hours'))
                        if reco.category == 'deduction' or reco.category == 'tax':
                            amount = -(computation_amount*total_salary)/100
                        else:
                            amount = (computation_amount*total_salary)/100
                    print("############",reco)
                    self.update({
                        'salary_computation_ids':[(fields.Command.create({
                            'rules_id':reco,
                            'category':reco.category,
                            'type':reco.amount_type,
                            'rate':reco.computation_amount,
                            'amount':amount

                        }))]
                    })
        else:
            self.update({
                'salary_computation_time_ids': [(fields.Command.clear())]
            })
            self.update({
                'salary_computation_ids': [(fields.Command.clear())]
            })



