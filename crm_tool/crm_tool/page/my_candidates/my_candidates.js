var my_candidates_redirecting = false;
frappe.pages['my-candidates'].on_page_show = function(wrapper) {
    if (my_candidates_redirecting) return;
    my_candidates_redirecting = true;
    localStorage.setItem('candidate_filter_intent', 'my_candidates');
    frappe.set_route("List", "Candidate", "List");
    setTimeout(function() { my_candidates_redirecting = false; }, 1000);
};
