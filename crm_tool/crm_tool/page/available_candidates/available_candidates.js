var available_redirecting = false;
frappe.pages['available-candidates'].on_page_show = function(wrapper) {
    if (available_redirecting) return;
    available_redirecting = true;
    localStorage.setItem('candidate_filter_intent', 'available');
    frappe.set_route("List", "Candidate", "List");
    setTimeout(function() { available_redirecting = false; }, 1000);
};
