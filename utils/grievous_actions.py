"""
Grievous Actions Module

This module defines all possible provisioning actions that can be executed
by the Grievous system. Actions are used throughout the system for:
- Task creation and queueing
- Connector task processing
- Audit logging
- Rules engine
- Webhook handling

Action naming convention: <VERB>_<RESOURCE>
Examples: CREATE_USER, UPDATE_GROUP, DISABLE_USER
"""

from enum import Enum
from typing import Dict, List, Set


# ============================================================================
# USER ACTIONS
# ============================================================================

class UserAction:
    """Actions related to user account management"""
    
    # Core user lifecycle
    CREATE_USER = "CREATE_USER"
    UPDATE_USER = "UPDATE_USER"
    DISABLE_USER = "DISABLE_USER"
    ENABLE_USER = "ENABLE_USER"
    DELETE_USER = "DELETE_USER"
    
    # Password management
    RESET_PASSWORD = "RESET_PASSWORD"
    FORCE_PASSWORD_CHANGE = "FORCE_PASSWORD_CHANGE"
    UNLOCK_ACCOUNT = "UNLOCK_ACCOUNT"
    
    # Account modifications
    RENAME_USER = "RENAME_USER"
    MOVE_USER = "MOVE_USER"  # Move to different OU
    CHANGE_USER_EMAIL = "CHANGE_USER_EMAIL"
    CHANGE_USER_MANAGER = "CHANGE_USER_MANAGER"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all user actions"""
        return [
            cls.CREATE_USER,
            cls.UPDATE_USER,
            cls.DISABLE_USER,
            cls.ENABLE_USER,
            cls.DELETE_USER,
            cls.RESET_PASSWORD,
            cls.FORCE_PASSWORD_CHANGE,
            cls.UNLOCK_ACCOUNT,
            cls.RENAME_USER,
            cls.MOVE_USER,
            cls.CHANGE_USER_EMAIL,
            cls.CHANGE_USER_MANAGER,
        ]


# ============================================================================
# GROUP ACTIONS
# ============================================================================

class GroupAction:
    """Actions related to group management"""
    
    # Group lifecycle
    CREATE_GROUP = "CREATE_GROUP"
    UPDATE_GROUP = "UPDATE_GROUP"
    DELETE_GROUP = "DELETE_GROUP"
    RENAME_GROUP = "RENAME_GROUP"
    
    # Group membership
    ADD_USER_TO_GROUP = "ADD_USER_TO_GROUP"
    REMOVE_USER_FROM_GROUP = "REMOVE_USER_FROM_GROUP"
    SYNC_GROUP_MEMBERS = "SYNC_GROUP_MEMBERS"  # Sync entire membership list
    
    # Nested groups
    ADD_GROUP_TO_GROUP = "ADD_GROUP_TO_GROUP"
    REMOVE_GROUP_FROM_GROUP = "REMOVE_GROUP_FROM_GROUP"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all group actions"""
        return [
            cls.CREATE_GROUP,
            cls.UPDATE_GROUP,
            cls.DELETE_GROUP,
            cls.RENAME_GROUP,
            cls.ADD_USER_TO_GROUP,
            cls.REMOVE_USER_FROM_GROUP,
            cls.SYNC_GROUP_MEMBERS,
            cls.ADD_GROUP_TO_GROUP,
            cls.REMOVE_GROUP_FROM_GROUP,
        ]


# ============================================================================
# PERMISSION ACTIONS
# ============================================================================

class PermissionAction:
    """Actions related to permissions and access control"""
    
    # Permission assignment
    GRANT_PERMISSION = "GRANT_PERMISSION"
    REVOKE_PERMISSION = "REVOKE_PERMISSION"
    UPDATE_PERMISSIONS = "UPDATE_PERMISSIONS"
    
    # Role-based access
    ASSIGN_ROLE = "ASSIGN_ROLE"
    REMOVE_ROLE = "REMOVE_ROLE"
    
    # Resource access
    GRANT_RESOURCE_ACCESS = "GRANT_RESOURCE_ACCESS"
    REVOKE_RESOURCE_ACCESS = "REVOKE_RESOURCE_ACCESS"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all permission actions"""
        return [
            cls.GRANT_PERMISSION,
            cls.REVOKE_PERMISSION,
            cls.UPDATE_PERMISSIONS,
            cls.ASSIGN_ROLE,
            cls.REMOVE_ROLE,
            cls.GRANT_RESOURCE_ACCESS,
            cls.REVOKE_RESOURCE_ACCESS,
        ]


# ============================================================================
# ORGANIZATIONAL UNIT ACTIONS
# ============================================================================

class OUAction:
    """Actions related to Organizational Units"""
    
    CREATE_OU = "CREATE_OU"
    UPDATE_OU = "UPDATE_OU"
    DELETE_OU = "DELETE_OU"
    MOVE_OU = "MOVE_OU"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all OU actions"""
        return [
            cls.CREATE_OU,
            cls.UPDATE_OU,
            cls.DELETE_OU,
            cls.MOVE_OU,
        ]


# ============================================================================
# OFFBOARDING ACTIONS
# ============================================================================

class OffboardingAction:
    """Actions specific to employee offboarding"""
    
    # Full offboarding workflow
    OFFBOARD_USER = "OFFBOARD_USER"  # Master action that triggers multiple sub-actions
    
    # Individual offboarding steps
    DISABLE_ALL_ACCOUNTS = "DISABLE_ALL_ACCOUNTS"
    REVOKE_ALL_ACCESS = "REVOKE_ALL_ACCESS"
    REMOVE_FROM_ALL_GROUPS = "REMOVE_FROM_ALL_GROUPS"
    TRANSFER_FILE_OWNERSHIP = "TRANSFER_FILE_OWNERSHIP"
    FORWARD_EMAIL = "FORWARD_EMAIL"
    CONVERT_TO_SHARED_MAILBOX = "CONVERT_TO_SHARED_MAILBOX"
    REVOKE_LICENSES = "REVOKE_LICENSES"
    BACKUP_USER_DATA = "BACKUP_USER_DATA"
    SCHEDULE_ACCOUNT_DELETION = "SCHEDULE_ACCOUNT_DELETION"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all offboarding actions"""
        return [
            cls.OFFBOARD_USER,
            cls.DISABLE_ALL_ACCOUNTS,
            cls.REVOKE_ALL_ACCESS,
            cls.REMOVE_FROM_ALL_GROUPS,
            cls.TRANSFER_FILE_OWNERSHIP,
            cls.FORWARD_EMAIL,
            cls.CONVERT_TO_SHARED_MAILBOX,
            cls.REVOKE_LICENSES,
            cls.BACKUP_USER_DATA,
            cls.SCHEDULE_ACCOUNT_DELETION,
        ]


# ============================================================================
# INTEGRATION ACTIONS (SaaS Apps)
# ============================================================================

class IntegrationAction:
    """Actions for third-party SaaS application provisioning"""
    
    # Generic SaaS actions
    PROVISION_SAAS_USER = "PROVISION_SAAS_USER"
    DEPROVISION_SAAS_USER = "DEPROVISION_SAAS_USER"
    UPDATE_SAAS_USER = "UPDATE_SAAS_USER"
    SYNC_SAAS_USER = "SYNC_SAAS_USER"
    
    # License management
    ASSIGN_LICENSE = "ASSIGN_LICENSE"
    REVOKE_LICENSE = "REVOKE_LICENSE"
    
    # Specific integrations
    PROVISION_GOOGLE_WORKSPACE = "PROVISION_GOOGLE_WORKSPACE"
    PROVISION_OFFICE365 = "PROVISION_OFFICE365"
    PROVISION_OKTA = "PROVISION_OKTA"
    PROVISION_SLACK = "PROVISION_SLACK"
    PROVISION_GITHUB = "PROVISION_GITHUB"
    PROVISION_AWS = "PROVISION_AWS"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all integration actions"""
        return [
            cls.PROVISION_SAAS_USER,
            cls.DEPROVISION_SAAS_USER,
            cls.UPDATE_SAAS_USER,
            cls.SYNC_SAAS_USER,
            cls.ASSIGN_LICENSE,
            cls.REVOKE_LICENSE,
            cls.PROVISION_GOOGLE_WORKSPACE,
            cls.PROVISION_OFFICE365,
            cls.PROVISION_OKTA,
            cls.PROVISION_SLACK,
            cls.PROVISION_GITHUB,
            cls.PROVISION_AWS,
        ]


# ============================================================================
# SYSTEM ACTIONS
# ============================================================================

class SystemAction:
    """Actions for system-level operations"""
    
    # Testing & validation
    HELLO_WORLD = "HELLO_WORLD"
    TEST_CONNECTION = "TEST_CONNECTION"
    VALIDATE_CREDENTIALS = "VALIDATE_CREDENTIALS"
    
    # Synchronization
    SYNC_ALL_USERS = "SYNC_ALL_USERS"
    SYNC_ALL_GROUPS = "SYNC_ALL_GROUPS"
    FULL_SYNC = "FULL_SYNC"
    
    # Maintenance
    CLEANUP_STALE_ACCOUNTS = "CLEANUP_STALE_ACCOUNTS"
    AUDIT_PERMISSIONS = "AUDIT_PERMISSIONS"
    GENERATE_REPORT = "GENERATE_REPORT"
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all system actions"""
        return [
            cls.HELLO_WORLD,
            cls.TEST_CONNECTION,
            cls.VALIDATE_CREDENTIALS,
            cls.SYNC_ALL_USERS,
            cls.SYNC_ALL_GROUPS,
            cls.FULL_SYNC,
            cls.CLEANUP_STALE_ACCOUNTS,
            cls.AUDIT_PERMISSIONS,
            cls.GENERATE_REPORT,
        ]


# ============================================================================
# ACTION METADATA
# ============================================================================

class ActionMetadata:
    """Metadata about actions for validation and documentation"""
    
    # Map actions to their categories
    ACTION_CATEGORIES: Dict[str, str] = {
        **{action: "user" for action in UserAction.all()},
        **{action: "group" for action in GroupAction.all()},
        **{action: "permission" for action in PermissionAction.all()},
        **{action: "ou" for action in OUAction.all()},
        **{action: "offboarding" for action in OffboardingAction.all()},
        **{action: "integration" for action in IntegrationAction.all()},
        **{action: "system" for action in SystemAction.all()},
    }
    
    # Actions that require immediate execution (high priority)
    URGENT_ACTIONS: Set[str] = {
        UserAction.DISABLE_USER,
        UserAction.DELETE_USER,
        OffboardingAction.OFFBOARD_USER,
        OffboardingAction.DISABLE_ALL_ACCOUNTS,
        OffboardingAction.REVOKE_ALL_ACCESS,
    }
    
    # Actions that can be batched (low priority)
    BATCHABLE_ACTIONS: Set[str] = {
        UserAction.UPDATE_USER,
        GroupAction.ADD_USER_TO_GROUP,
        GroupAction.REMOVE_USER_FROM_GROUP,
        PermissionAction.UPDATE_PERMISSIONS,
    }
    
    # Actions that should be logged in audit trail
    AUDITABLE_ACTIONS: Set[str] = set(ACTION_CATEGORIES.keys()) - {
        SystemAction.HELLO_WORLD,
        SystemAction.TEST_CONNECTION,
    }
    
    # Actions that modify user state (trigger notifications)
    USER_MODIFYING_ACTIONS: Set[str] = {
        UserAction.CREATE_USER,
        UserAction.UPDATE_USER,
        UserAction.DISABLE_USER,
        UserAction.ENABLE_USER,
        UserAction.DELETE_USER,
        UserAction.RESET_PASSWORD,
        OffboardingAction.OFFBOARD_USER,
    }
    
    # Actions that require approval workflow (future feature)
    REQUIRES_APPROVAL: Set[str] = {
        UserAction.DELETE_USER,
        OUAction.DELETE_OU,
        PermissionAction.GRANT_RESOURCE_ACCESS,
    }
    
    # Required fields for each action type
    REQUIRED_FIELDS: Dict[str, List[str]] = {
        UserAction.CREATE_USER: [
            "username", "email", "first_name", "last_name", "department"
        ],
        UserAction.UPDATE_USER: [
            "username"
        ],
        UserAction.DISABLE_USER: [
            "username"
        ],
        UserAction.ENABLE_USER: [
            "username"
        ],
        UserAction.DELETE_USER: [
            "username"
        ],
        GroupAction.ADD_USER_TO_GROUP: [
            "username", "group_name"
        ],
        GroupAction.REMOVE_USER_FROM_GROUP: [
            "username", "group_name"
        ],
        GroupAction.CREATE_GROUP: [
            "group_name", "description"
        ],
        OffboardingAction.OFFBOARD_USER: [
            "username", "manager_username"  # For file transfer
        ],
        SystemAction.HELLO_WORLD: [
            "message"
        ],
    }
    
    # Human-readable descriptions
    ACTION_DESCRIPTIONS: Dict[str, str] = {
        UserAction.CREATE_USER: "Create a new user account in Active Directory",
        UserAction.UPDATE_USER: "Update user attributes (name, email, department, etc.)",
        UserAction.DISABLE_USER: "Disable user account (keep data, revoke access)",
        UserAction.ENABLE_USER: "Re-enable a previously disabled user account",
        UserAction.DELETE_USER: "Permanently delete user account and data",
        UserAction.RESET_PASSWORD: "Reset user password and optionally force change on next login",
        GroupAction.ADD_USER_TO_GROUP: "Add user to an Active Directory group",
        GroupAction.REMOVE_USER_FROM_GROUP: "Remove user from an Active Directory group",
        GroupAction.CREATE_GROUP: "Create a new Active Directory group",
        OffboardingAction.OFFBOARD_USER: "Execute full offboarding workflow for terminated employee",
        SystemAction.HELLO_WORLD: "Test action for system verification",
    }


# ============================================================================
# COMBINED ACTION CLASS (Convenience)
# ============================================================================

class GrievousAction:
    """
    Combined class with all actions for easy import.
    
    Usage:
        from app.core.grievous_actions import GrievousAction
        
        action = GrievousAction.CREATE_USER
        if GrievousAction.is_valid(action):
            ...
    """
    
    # User actions
    CREATE_USER = UserAction.CREATE_USER
    UPDATE_USER = UserAction.UPDATE_USER
    DISABLE_USER = UserAction.DISABLE_USER
    ENABLE_USER = UserAction.ENABLE_USER
    DELETE_USER = UserAction.DELETE_USER
    RESET_PASSWORD = UserAction.RESET_PASSWORD
    FORCE_PASSWORD_CHANGE = UserAction.FORCE_PASSWORD_CHANGE
    UNLOCK_ACCOUNT = UserAction.UNLOCK_ACCOUNT
    RENAME_USER = UserAction.RENAME_USER
    MOVE_USER = UserAction.MOVE_USER
    CHANGE_USER_EMAIL = UserAction.CHANGE_USER_EMAIL
    CHANGE_USER_MANAGER = UserAction.CHANGE_USER_MANAGER
    
    # Group actions
    CREATE_GROUP = GroupAction.CREATE_GROUP
    UPDATE_GROUP = GroupAction.UPDATE_GROUP
    DELETE_GROUP = GroupAction.DELETE_GROUP
    RENAME_GROUP = GroupAction.RENAME_GROUP
    ADD_USER_TO_GROUP = GroupAction.ADD_USER_TO_GROUP
    REMOVE_USER_FROM_GROUP = GroupAction.REMOVE_USER_FROM_GROUP
    SYNC_GROUP_MEMBERS = GroupAction.SYNC_GROUP_MEMBERS
    ADD_GROUP_TO_GROUP = GroupAction.ADD_GROUP_TO_GROUP
    REMOVE_GROUP_FROM_GROUP = GroupAction.REMOVE_GROUP_FROM_GROUP
    
    # Permission actions
    GRANT_PERMISSION = PermissionAction.GRANT_PERMISSION
    REVOKE_PERMISSION = PermissionAction.REVOKE_PERMISSION
    UPDATE_PERMISSIONS = PermissionAction.UPDATE_PERMISSIONS
    ASSIGN_ROLE = PermissionAction.ASSIGN_ROLE
    REMOVE_ROLE = PermissionAction.REMOVE_ROLE
    GRANT_RESOURCE_ACCESS = PermissionAction.GRANT_RESOURCE_ACCESS
    REVOKE_RESOURCE_ACCESS = PermissionAction.REVOKE_RESOURCE_ACCESS
    
    # OU actions
    CREATE_OU = OUAction.CREATE_OU
    UPDATE_OU = OUAction.UPDATE_OU
    DELETE_OU = OUAction.DELETE_OU
    MOVE_OU = OUAction.MOVE_OU
    
    # Offboarding actions
    OFFBOARD_USER = OffboardingAction.OFFBOARD_USER
    DISABLE_ALL_ACCOUNTS = OffboardingAction.DISABLE_ALL_ACCOUNTS
    REVOKE_ALL_ACCESS = OffboardingAction.REVOKE_ALL_ACCESS
    REMOVE_FROM_ALL_GROUPS = OffboardingAction.REMOVE_FROM_ALL_GROUPS
    TRANSFER_FILE_OWNERSHIP = OffboardingAction.TRANSFER_FILE_OWNERSHIP
    FORWARD_EMAIL = OffboardingAction.FORWARD_EMAIL
    CONVERT_TO_SHARED_MAILBOX = OffboardingAction.CONVERT_TO_SHARED_MAILBOX
    REVOKE_LICENSES = OffboardingAction.REVOKE_LICENSES
    BACKUP_USER_DATA = OffboardingAction.BACKUP_USER_DATA
    SCHEDULE_ACCOUNT_DELETION = OffboardingAction.SCHEDULE_ACCOUNT_DELETION
    
    # Integration actions
    PROVISION_SAAS_USER = IntegrationAction.PROVISION_SAAS_USER
    DEPROVISION_SAAS_USER = IntegrationAction.DEPROVISION_SAAS_USER
    UPDATE_SAAS_USER = IntegrationAction.UPDATE_SAAS_USER
    SYNC_SAAS_USER = IntegrationAction.SYNC_SAAS_USER
    ASSIGN_LICENSE = IntegrationAction.ASSIGN_LICENSE
    REVOKE_LICENSE = IntegrationAction.REVOKE_LICENSE
    PROVISION_GOOGLE_WORKSPACE = IntegrationAction.PROVISION_GOOGLE_WORKSPACE
    PROVISION_OFFICE365 = IntegrationAction.PROVISION_OFFICE365
    PROVISION_OKTA = IntegrationAction.PROVISION_OKTA
    PROVISION_SLACK = IntegrationAction.PROVISION_SLACK
    PROVISION_GITHUB = IntegrationAction.PROVISION_GITHUB
    PROVISION_AWS = IntegrationAction.PROVISION_AWS
    
    # System actions
    HELLO_WORLD = SystemAction.HELLO_WORLD
    TEST_CONNECTION = SystemAction.TEST_CONNECTION
    VALIDATE_CREDENTIALS = SystemAction.VALIDATE_CREDENTIALS
    SYNC_ALL_USERS = SystemAction.SYNC_ALL_USERS
    SYNC_ALL_GROUPS = SystemAction.SYNC_ALL_GROUPS
    FULL_SYNC = SystemAction.FULL_SYNC
    CLEANUP_STALE_ACCOUNTS = SystemAction.CLEANUP_STALE_ACCOUNTS
    AUDIT_PERMISSIONS = SystemAction.AUDIT_PERMISSIONS
    GENERATE_REPORT = SystemAction.GENERATE_REPORT
    
    @classmethod
    def all(cls) -> List[str]:
        """Get all actions across all categories"""
        return (
            UserAction.all() +
            GroupAction.all() +
            PermissionAction.all() +
            OUAction.all() +
            OffboardingAction.all() +
            IntegrationAction.all() +
            SystemAction.all()
        )
    
    @classmethod
    def is_valid(cls, action: str) -> bool:
        """Check if an action is valid"""
        return action in ActionMetadata.ACTION_CATEGORIES
    
    @classmethod
    def get_category(cls, action: str) -> str:
        """Get the category of an action"""
        return ActionMetadata.ACTION_CATEGORIES.get(action, "unknown")
    
    @classmethod
    def is_urgent(cls, action: str) -> bool:
        """Check if action requires urgent execution"""
        return action in ActionMetadata.URGENT_ACTIONS
    
    @classmethod
    def is_batchable(cls, action: str) -> bool:
        """Check if action can be batched"""
        return action in ActionMetadata.BATCHABLE_ACTIONS
    
    @classmethod
    def is_auditable(cls, action: str) -> bool:
        """Check if action should be logged in audit trail"""
        return action in ActionMetadata.AUDITABLE_ACTIONS
    
    @classmethod
    def requires_approval(cls, action: str) -> bool:
        """Check if action requires approval workflow"""
        return action in ActionMetadata.REQUIRES_APPROVAL
    
    @classmethod
    def get_required_fields(cls, action: str) -> List[str]:
        """Get required fields for an action"""
        return ActionMetadata.REQUIRED_FIELDS.get(action, [])
    
    @classmethod
    def get_description(cls, action: str) -> str:
        """Get human-readable description of an action"""
        return ActionMetadata.ACTION_DESCRIPTIONS.get(
            action, 
            f"Action: {action}"
        )
    
    @classmethod
    def validate_payload(cls, action: str, payload: dict) -> tuple[bool, List[str]]:
        """
        Validate that a payload contains all required fields for an action.
        
        Returns:
            (is_valid, missing_fields)
        """
        required_fields = cls.get_required_fields(action)
        missing_fields = [
            field for field in required_fields 
            if field not in payload or payload[field] is None
        ]
        
        return len(missing_fields) == 0, missing_fields


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

"""
Example Usage:

1. Import actions:
    from app.core.grievous_actions import GrievousAction
    
2. Use in task creation:
    task = {
        "action": GrievousAction.CREATE_USER,
        "payload": {
            "username": "john.doe",
            "email": "john.doe@company.com",
            "first_name": "John",
            "last_name": "Doe",
            "department": "Engineering"
        }
    }

3. Validate action:
    if GrievousAction.is_valid(task["action"]):
        category = GrievousAction.get_category(task["action"])
        print(f"Valid action in category: {category}")

4. Validate payload:
    is_valid, missing = GrievousAction.validate_payload(
        task["action"], 
        task["payload"]
    )
    if not is_valid:
        print(f"Missing required fields: {missing}")

5. Check action properties:
    if GrievousAction.is_urgent(task["action"]):
        print("This action requires immediate execution!")
    
    if GrievousAction.is_auditable(task["action"]):
        audit_logger.log(task)

6. Get action info:
    description = GrievousAction.get_description(task["action"])
    print(description)

7. In connector task processing:
    action = task.get("action")
    if action == GrievousAction.CREATE_USER:
        handle_create_user(task["payload"])
    elif action == GrievousAction.DISABLE_USER:
        handle_disable_user(task["payload"])
    elif action == GrievousAction.ADD_USER_TO_GROUP:
        handle_add_to_group(task["payload"])
"""