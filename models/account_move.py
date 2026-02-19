from odoo import models, api, exceptions, fields, _

class AccountJournal(models.Model):
    _inherit = 'account.journal'

    restrict_cancel_by_journal = fields.Boolean(
        string="Restringir acciones sobre facturas del diario",
        help="Si está activado, las facturas en estado 'Publicado' asociadas a este diario no pueden ser canceladas, eliminadas ni restablecidas a borrador."
    )

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_cancel(self):
        for record in self:
            # Verificamos si la factura está en estado 'posted' y si la validación por diario está activa
            if record.move_type in ('out_invoice', 'out_refund') and record.state == 'posted':
                if record.journal_id.restrict_cancel_by_journal:
                    raise exceptions.UserError(_("Es una factura electrónica impactada en ARCA, cree una nota de crédito."))
        return super(AccountMove, self).action_cancel()

    def button_draft(self):
        for record in self:
            if record.move_type in ('out_invoice', 'out_refund') and record.state == 'posted':
                if record.journal_id.restrict_cancel_by_journal:
                    raise exceptions.UserError(_("Es una factura electrónica impactada en ARCA, cree una nota de crédito."))
        return super(AccountMove, self).button_draft()

    def unlink(self):
        for record in self:
            if record.move_type in ('out_invoice', 'out_refund') and record.state == 'posted':
                if record.journal_id.restrict_cancel_by_journal:
                    raise exceptions.UserError(_("Es una factura electrónica impactada en ARCA, cree una nota de crédito."))
        return super(AccountMove, self).unlink()
