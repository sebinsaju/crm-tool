
frappe.listview_settings['Candidate'] = frappe.listview_settings['Candidate'] || {};
frappe.listview_settings['Candidate'].onload = function(listview) {
    if (frappe.route_options) {
        listview.filter_area.clear();
        if (frappe.route_options.status) {
            if (Array.isArray(frappe.route_options.status)) {
                listview.filter_area.add([['Candidate', 'status', frappe.route_options.status[0], frappe.route_options.status[1]]]);
            } else {
                listview.filter_area.add([['Candidate', 'status', '=', frappe.route_options.status]]);
            }
        }
        if (frappe.route_options.taken_by) {
            listview.filter_area.add([['Candidate', 'taken_by', '=', frappe.route_options.taken_by]]);
        }
        frappe.route_options = null;
    }
};
