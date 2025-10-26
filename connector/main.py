import time
import signal
import sys
from datetime import datetime
from .config import Config
from .api_client import APIClient
from utils.grievous_actions import GrievousAction
from .ldap_handler import LdapHandler

class GrievousConnector:
    """Main connector class for polling and processing tasks."""

    def __init__(self, config: Config):
        self.config = config
        self.client = APIClient(config)
        self.running = True
        self.iteration = 0
        self.ldap_handler = LdapHandler(config)

        # Register signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._handle_shutdown)
        signal.signal(signal.SIGTERM, self._handle_shutdown)

    def _handle_shutdown(self, signum, frame):
        """Handle graceful shutdown on CTRL+C."""
        print("\n\n✋ Shutting down...")
        self.running = False
        self.client.close()
        sys.exit(0)

    def _print_banner(self):
        """Print startup banner."""
        print("\n" + "=" * 50)
        print("🚀 Grievous Connector starting...")
        print("=" * 50)
        print(f"   Connector ID: {self.config.connector_id}")
        print(f"   API URL: {self.config.api_url}")
        print(f"   Poll interval: {self.config.poll_interval_seconds}s")
        print("=" * 50 + "\n")

    def _send_heartbeat(self):
        """Send heartbeat to API."""
        result = self.client.send_heartbeat(version="0.1.0")

        if result.get("status") == "received":
            message = result.get("message", "Heartbeat received")
            print(f"   ✅ Heartbeat sent: {message}")
            return True
        else:
            error = result.get("message", "Unknown error")
            print(f"   ❌ Heartbeat failed: {error}")
            return False

    def _fetch_and_process_tasks(self):
        """Fetch tasks from API and process them."""
        result = self.client.fetch_tasks()
        tasks = result.get("tasks", [])

        if not tasks:
            print("   📋 No tasks available")
            return

        print(f"   📋 Received {len(tasks)} task(s)")

        for task in tasks:
            self._process_task(task)

    def _get_user_action_handler(self, action: str):
        """Map USER actions to their corresponding handler methods."""
        action_mapping = {
            GrievousAction.CREATE_USER: self.ldap_handler.handle_user_create,
            GrievousAction.UPDATE_USER: self.ldap_handler.handle_user_update,
            GrievousAction.DISABLE_USER: self.ldap_handler.handle_user_disable,
            GrievousAction.ENABLE_USER: self.ldap_handler.handle_user_enable,
            GrievousAction.DELETE_USER: self.ldap_handler.handle_user_delete,
            GrievousAction.RESET_PASSWORD: self.ldap_handler.handle_user_reset_password,
            GrievousAction.FORCE_PASSWORD_CHANGE: self.ldap_handler.handle_user_force_password_change,
            GrievousAction.UNLOCK_ACCOUNT: self.ldap_handler.handle_user_unlock_account,
            GrievousAction.RENAME_USER: self.ldap_handler.handle_user_rename,
            GrievousAction.MOVE_USER: self.ldap_handler.handle_user_move,
            GrievousAction.CHANGE_USER_EMAIL: self.ldap_handler.handle_user_change_email,
            GrievousAction.CHANGE_USER_MANAGER: self.ldap_handler.handle_user_change_manager,
        }
        return action_mapping.get(action)

    def _process_task(self, task: dict):
        """Process a single task"""
        task_id = task.get("id")
        action = task.get("action")
        payload = task.get("payload", {})

        print(f"   🔄 Processing task {task_id}: {action}")

        try:
            if action == GrievousAction.HELLO_WORLD:
                message = payload.get("message", "No message")
                print(f"      💬 {message}")
                result = {"message": "Processed successfully", "timestamp": datetime.now().isoformat()}

                # Report success
                self.client.report_task_result(task_id, True, result)
                print(f"      ✅ Task completed!")
            else:
                # Try to get a handler for USER actions
                handler = self._get_user_action_handler(action)
                if handler:
                    result = handler(payload)
                    self.client.report_task_result(task_id, True, result)
                    print(f"      ✅ Task completed!")
                else:
                    print(f"      ⚠️  Unknown action: {action}")
                    self.client.report_task_result(task_id, False, error=f"Unknown action: {action}")

        except Exception as e:
            print(f"      ❌ Task failed: {e}")
            self.client.report_task_result(task_id, False, error=str(e))
    def run(self):
        """Main event loop."""
        self._print_banner()

        while self.running:
            self.iteration += 1

            # Print iteration header
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] Iteration #{self.iteration}")

            # Send heartbeat
            self._send_heartbeat()

            # Fetch and process tasks
            self._fetch_and_process_tasks()

            # Print separator and sleep
            print()

            # Sleep until next iteration
            time.sleep(self.config.poll_interval_seconds)


def main():
    """Entry point for the connector."""
    try:
        config = Config(config_path="config.json")
        connector = GrievousConnector(config)
        connector.run()
    except KeyboardInterrupt:
        print("\n✋ Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
