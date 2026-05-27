from django.apps import AppConfig


class CmmcAuditConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'coldfront.plugins.cmmc_audit'
    label = 'cmmc_audit'
    verbose_name = 'CMMC Audit'

    def ready(self):
        from .allocation_workflow_audit import install_allocation_workflow_audit_patch
        from .admin_audit import install_admin_audit_patch
        from .project_review_audit import install_project_review_audit_patch
        from . import signals  # noqa: F401

        install_admin_audit_patch()
        install_allocation_workflow_audit_patch()
        install_project_review_audit_patch()
