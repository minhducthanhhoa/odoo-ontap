# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class hotel_manager(models.Model):
#     _name = 'hotel_manager.hotel_manager'
#     _description = 'hotel_manager.hotel_manager'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

