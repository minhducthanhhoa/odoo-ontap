# -*- coding: utf-8 -*-
{
    'name': "hotel_manager",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "duc",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',

        'data/sequence.xml',

        # LOAD ACTION TRƯỚC
        'views/room_type_views.xml',
        'views/service_views.xml',
        'views/customer_views.xml',
        'views/room_views.xml',
        'views/booking_views.xml',

        # MENU LOAD SAU CÙNG
        'views/menu.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
    'installable': True,
    'license': "LGPL-3"
}

