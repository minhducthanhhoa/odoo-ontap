from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta


class HotelBooking(models.Model):
    _name = 'hotel.booking'
    _description = 'Hotel Booking'
    _rec_name = 'code'

    code = fields.Char(
        default=lambda self: self.env['ir.sequence'].next_by_code('hotel.booking'),
        readonly=True
    )

    check_in = fields.Date(default=fields.Date.today)
    check_out = fields.Date()
    duration = fields.Integer(compute='_compute_duration', store=True)
    total_amount = fields.Float(compute='_compute_total_amount', store=True)

    state = fields.Selection([
        ('draft', 'Nháp'),
        ('confirmed', 'Đã xác nhận'),
        ('done', 'Hoàn thành')
    ], default='draft')

    customer_id = fields.Many2one('hotel.customer', required=True)
    room_id = fields.Many2one('hotel.room', required=True)
    service_ids = fields.Many2many('hotel.service')

    # ===== COMPUTE =====
    @api.depends('check_in', 'check_out')
    def _compute_duration(self):
        for rec in self:
            if rec.check_in and rec.check_out:
                rec.duration = (rec.check_out - rec.check_in).days
            else:
                rec.duration = 0

    @api.depends('duration', 'room_id.price_per_night', 'service_ids.price')
    def _compute_total_amount(self):
        for rec in self:
            room_cost = rec.room_id.price_per_night * rec.duration if rec.room_id else 0
            service_cost = sum(rec.service_ids.mapped('price'))
            rec.total_amount = room_cost + service_cost

    # ===== ONCHANGE =====
    @api.onchange('room_id')
    def _onchange_room(self):
        if self.room_id and self.room_id.status == 'maintenance':
            return {
                'warning': {
                    'title': 'Cảnh báo',
                    'message': 'Phòng này đang bảo trì, vui lòng chọn phòng khác!'
                }
            }

    @api.onchange('check_in')
    def _onchange_check_in(self):
        if self.check_in:
            self.check_out = self.check_in + timedelta(days=1)

    # ===== CONSTRAINTS =====
    @api.constrains('check_in', 'check_out')
    def _check_date_logic(self):
        for rec in self:
            if rec.check_in and rec.check_out and rec.check_out <= rec.check_in:
                raise ValidationError('Ngày trả phòng không hợp lệ!')

    @api.constrains('room_id')
    def _check_room_status(self):
        for rec in self:
            if rec.room_id.status == 'occupied':
                raise ValidationError('Phòng này đang có khách ở!')
