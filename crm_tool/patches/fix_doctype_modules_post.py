import frappe

def execute():
    frappe.db.set_value('DocType', 'Candidate', 'module', 'CRM Tool')
    frappe.db.set_value('DocType', 'Client Company', 'module', 'CRM Tool')
    frappe.db.commit()
