var all_candidates_redirecting = false;
frappe.pages['all-candidates'].on_page_show = function(wrapper) {
    if (all_candidates_redirecting) return;
    all_candidates_redirecting = true;
    localStorage.setItem('candidate_filter_intent', 'all');
    frappe.set_route("List", "Candidate", "List");
    setTimeout(function() { all_candidates_redirecting = false; }, 1000);
};
