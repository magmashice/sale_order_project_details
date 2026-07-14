{
    'name': 'Sale Order Project Details',
    'version': '17.0.1.0.0',
    'category': 'Sales',
    'summary': 'Add project management fields to sale orders',
    'description': """
        Extends Sale Order with project reference, priority, budget,
        technologies, requirements, and more.
    """,
    'author': 'WeasyDoo',
    'depends': ['sale', 'base'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'security/record_rules.xml',
        'views/sale_order_view.xml',
        'views/technology_view.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}