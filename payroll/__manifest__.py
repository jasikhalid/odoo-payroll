{
    'name': 'Payroll',
    'application': True,
    'version' : '1.0',
    'depends': ['base', 'hr', 'hr_expense','hr_holidays','hr_attendance'],
    'data': [
        'security/ir.model.access.csv',
        'views/hr_payslip_views.xml',
        'views/salary_rule_views.xml',
        'views/hr_payroll_structure_type_views.xml',
        'views/hr_leave_type_views.xml',
        'views/payroll_menu.xml',
    ],
}
