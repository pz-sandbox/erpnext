import frappe


def get_context(context):
	context.no_cache = 1

	if frappe.session.user == "Guest":
		frappe.throw("Not permitted", frappe.PermissionError)

	task = frappe.get_doc("Task", frappe.form_dict.task)

	if frappe.session.user != "Administrator" and task.project:
		project_user = frappe.db.get_value(
			"Project User",
			{"parent": task.project, "user": frappe.session.user},
			"user",
		)
		if not project_user:
			frappe.throw("Not permitted", frappe.PermissionError)

	context.comments = frappe.get_all(
		"Communication",
		filters={"reference_name": task.name, "comment_type": "comment"},
		fields=["subject", "sender_full_name", "communication_date"],
	)

	context.doc = task
