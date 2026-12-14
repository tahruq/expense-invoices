import frappe
from frappe import _
from erpnext.accounts.doctype.purchase_invoice.purchase_invoice import PurchaseInvoice


class ExpenseInvoice(PurchaseInvoice):
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.status_updater = []

	def validate(self):
		if (
			self.update_stock
			or self.is_return
			or self.is_subcontracted
			or self.is_internal_supplier
			or self.inter_company_invoice_reference
			or self.is_paid
			or self.is_opening == "Yes"
			or self.allocate_advances_automatically
			or self.advances
			or self.subscription
			or any(
				row.purchase_order
				or row.po_detail
				or row.purchase_receipt
				or row.pr_detail
				or row.is_fixed_asset
				or row.enable_deferred_expense
				for row in self.items
			)
		):
			frappe.throw(_("Expense Invoice supports standalone supplier bills paid through Payment Entry."))
		super().validate()

	def validate_for_repost(self):
		from erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger import (
			validate_docs_for_voucher_types,
		)

		validate_docs_for_voucher_types([self.doctype])
