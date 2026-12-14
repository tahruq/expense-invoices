# Expense Invoices

Staging app for ERPNext v16.62.0. Test on a fresh staging site with ERPNext installed. If the site already has an Expense Invoice DocType, resolve its ownership and review any records before installing this app.

From the Bench directory, after configuring Git access to the private repository:

```sh
bench get-app expense_invoices git@github.com:tahruq/expense-invoices.git
git -C apps/erpnext apply --check ../expense_invoices/erpnext-v16.62.0-expense-invoice.patch
git -C apps/erpnext apply ../expense_invoices/erpnext-v16.62.0-expense-invoice.patch
bench --site STAGING install-app expense_invoices
bench --site STAGING migrate
bench build --app erpnext
bench restart
```

Submit one Purchase Invoice and one Expense Invoice for the same supplier, company and payable account. In a new Pay Payment Entry, use Get Outstanding Invoices. Confirm both references appear, partially pay both, and verify cancellation restores both balances.

This build covers standalone supplier bills. Live Bench verification is pending.
