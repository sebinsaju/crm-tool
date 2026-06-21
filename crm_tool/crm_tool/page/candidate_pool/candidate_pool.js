var candidate_pool_redirecting = false;
frappe.pages['candidate-pool'].on_page_show = function(wrapper) {
    if (candidate_pool_redirecting) return;
    candidate_pool_redirecting = true;
    localStorage.setItem('candidate_filter_intent', 'available');
    frappe.set_route("List", "Candidate", "List");
    setTimeout(function() { candidate_pool_redirecting = false; }, 1000);
};
