import frappe

def create_workspace_icon(doc, method):
    roles = [r.role for r in doc.roles]
    
    if "Sales Executive" in roles:
        icon_name = "SE-" + doc.name
        if not frappe.db.exists("Desktop Icon", icon_name):
            frappe.db.sql("""
                INSERT IGNORE INTO `tabDesktop Icon` 
                (name, label, link_type, link_to, owner, standard, hidden, docstatus, idx)
                VALUES (%s, 'Sales Executive', 'Workspace Sidebar', 'Sales Executive', %s, 0, 0, 0, 0)
            """, (icon_name, doc.name))

    if "Admin" in roles:
        icon_name = "AD-" + doc.name
        if not frappe.db.exists("Desktop Icon", icon_name):
            frappe.db.sql("""
                INSERT IGNORE INTO `tabDesktop Icon`
                (name, label, link_type, link_to, owner, standard, hidden, docstatus, idx)
                VALUES (%s, 'Admin', 'Workspace Sidebar', 'Admin', %s, 0, 0, 0, 0)
            """, (icon_name, doc.name))

def before_save_user(doc, method):
    doc.send_welcome_email = 0

def candidate_permission_query(user):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)
    if "Sales Executive" in roles:
        return "((`tabCandidate`.status = 'Available') OR (`tabCandidate`.taken_by = '" + user + "'))"
    return ""

def candidate_has_permission(doc, user):
    if not user:
        user = frappe.session.user
    roles = frappe.get_roles(user)
    if "Sales Executive" in roles:
        if doc.status == "Available":
            return True
        if doc.taken_by == user:
            return True
        return False
    return True
