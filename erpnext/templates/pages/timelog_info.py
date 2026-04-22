import frappe


def get_context(context):
	context.no_cache = 1

	if frappe.session.user == "Guest":
		frappe.throw("Not permitted", frappe.PermissionError)

	timelog = frappe.get_doc("Time Log", frappe.form_dict.timelog)

	if frappe.session.user != "Administrator" and timelog.project:
		project_user = frappe.db.get_value(
			"Project User",
			{"parent": timelog.project, "user": frappe.session.user},
			"user",
		)
		if not project_user:
			frappe.throw("Not permitted", frappe.PermissionError)

	context.doc = timelog
