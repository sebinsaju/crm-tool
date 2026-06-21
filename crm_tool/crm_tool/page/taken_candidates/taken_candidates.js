var taken_redirecting = false;
frappe.pages['taken-candidates'].on_page_show = function(wrapper) {
    if (taken_redirecting) return;
    taken_redirecting = true;
    localStorage.setItem('candidate_filter_intent', 'taken');
    frappe.set_route("List", "Candidate", "List");
    setTimeout(function() { taken_redirecting = false; }, 1000);
};
