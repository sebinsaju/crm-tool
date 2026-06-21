app_name = "crm_tool"
app_title = "CRM Tool"
app_publisher = "Sebin"
app_description = "CRM Tool for managing clients and candidates"
app_email = "sebinsaju02@gmail.com"
app_license = "mit"

fixtures = [
    {"dt": "Role", "filters": [["name", "in", ["Sales Executive", "Admin"]]]},
    {"dt": "Workspace", "filters": [["module", "=", "CRM Tool"]]},
]

doc_events = {
    "User": {
        "before_save": "crm_tool.crm_tool.api.before_save_user",
        "on_update": "crm_tool.crm_tool.api.on_update_user",
        "after_insert": "crm_tool.crm_tool.api.on_update_user"
    },
    "Candidate": {
        "before_save": "crm_tool.crm_tool.api.before_save_candidate"
    }
}

permission_query_conditions = {
    "Candidate": "crm_tool.crm_tool.api.candidate_permission_query",
    "Client Company": "crm_tool.crm_tool.api.client_company_permission_query"
}

has_permission = {
    "Candidate": "crm_tool.crm_tool.api.candidate_has_permission",
    "Client Company": "crm_tool.crm_tool.api.client_company_has_permission"
}

on_login = "crm_tool.crm_tool.api.on_login"

role_home_page = {
    "Admin": "crm-admin",
    "Sales Executive": "crm-sales"
}





doctype_list_js = {"Candidate": "public/js/candidate_list.js"}
