var all_companies_redirecting = false;
frappe.pages['all-client-companies'].on_page_show = function(wrapper) {
    if (all_companies_redirecting) return;
    all_companies_redirecting = true;
    frappe.set_route("List", "Client Company", "List");
    setTimeout(function() { all_companies_redirecting = false; }, 1000);
};
