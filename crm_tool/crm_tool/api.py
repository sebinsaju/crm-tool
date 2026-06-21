import frappe

def before_save_user(doc, method):
    try:
        doc.send_welcome_email = 0
        roles = [r.role for r in doc.roles] if doc.roles else []
        if "Admin" in roles and "System Manager" not in roles:
            doc.append("roles", {"role": "System Manager"})
    except Exception:
        pass
    roles = [r.role for r in doc.roles]
    if "Admin" in roles and "System Manager" not in roles:
        doc.append("roles", {"role": "System Manager"})
    if "Sales Executive" in roles and "System Manager" in roles:
        doc.roles = [r for r in doc.roles if r.role != "System Manager"]

def on_update_user(doc, method):
    try:
        frappe.cache.hdel("home_page", doc.name)
        frappe.cache.hdel("roles", doc.name)
        frappe.cache.delete_key("home_page")
        frappe.db.set_value("User", doc.name, "home_settings", "")
        frappe.db.commit()
    except Exception:
        pass

def before_save_candidate(doc, method):
    if doc.status != "Available" and not doc.taken_by:
        doc.taken_by = frappe.session.user
    if doc.status == "Available":
        doc.taken_by = ""

def candidate_permission_query(user):
    if not user:
        user = frappe.session.user
    if "Administrator" in frappe.get_roles(user):
        return ""
    roles = frappe.get_roles(user)
    if "Admin" in roles:
        return ""
    if "Sales Executive" in roles:
        escaped = frappe.db.escape(user)
        return "(`tabCandidate`.`status` = 'Available' OR `tabCandidate`.`taken_by` = {0})".format(escaped)
    return "1=0"

def candidate_has_permission(doc, user):
    if not user:
        user = frappe.session.user
    if "Administrator" in frappe.get_roles(user):
        return True
    roles = frappe.get_roles(user)
    if "Admin" in roles:
        return True
    if "Sales Executive" in roles:
        if doc.status == "Available":
            return True
        if doc.taken_by == user:
            return True
        return False
    return False

def client_company_permission_query(user):
    if not user:
        user = frappe.session.user
    if "Administrator" in frappe.get_roles(user):
        return ""
    roles = frappe.get_roles(user)
    if "Admin" in roles:
        return ""
    if "Sales Executive" in roles:
        escaped = frappe.db.escape(user)
        return "`tabClient Company`.`owner` = {0}".format(escaped)
    return "1=0"

def client_company_has_permission(doc, user):
    if not user:
        user = frappe.session.user
    if "Administrator" in frappe.get_roles(user):
        return True
    roles = frappe.get_roles(user)
    if "Admin" in roles:
        return True
    if "Sales Executive" in roles:
        return doc.owner == user
    return False

def on_login(login_manager):
    try:
        user = login_manager.user
        if not user or user == "Guest":
            return
        frappe.cache.hdel("home_page", user)
        roles = frappe.get_roles(user)
        if "Admin" in roles:
            frappe.cache.hset("redirect_after_login", user, "/desk/crm-admin")
        elif "Sales Executive" in roles:
            frappe.cache.hset("redirect_after_login", user, "/desk/crm-sales")
    except Exception:
        pass

def get_home_page(bootinfo):
    user = frappe.session.user
    if not user or user == "Guest":
        return
    roles = frappe.get_roles(user)
    if "Admin" in roles:
        bootinfo.home_page = "crm-admin"
    elif "Sales Executive" in roles:
        bootinfo.home_page = "crm-sales"

def on_session_creation(login_manager):
    try:
        user = login_manager.user
        if not user or user == "Guest":
            return
        roles = frappe.get_roles(user)
        if "Admin" in roles:
            frappe.local.response["home_page"] = "desk/crm-admin"
        elif "Sales Executive" in roles:
            frappe.local.response["home_page"] = "desk/crm-sales"
    except Exception:
        pass
