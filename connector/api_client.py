import requests
import json
from typing import Dict, List, Optional
from .config import Config


class APIClient:
    """HTTP client for communicating with Grievous API."""

    def __init__(self, config: Config):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "User-Agent": "GrievousConnector/0.1.0",
            }
        )

    def send_heartbeat(self, version: str = "0.1.0") -> Dict:
        """Send connector heartbeat to API."""
        try:
            url = (
                f"{self.config.api_url}/api/v1/internal/heartbeat"
                f"?connector_id={self.config.connector_id}&version={version}"
            )

            response = self.session.post(url, timeout=10)
            response.raise_for_status()

            return response.json()
        except requests.RequestException as e:
            return {
                "status": "error",
                "message": str(e),
            }

    def fetch_tasks(self) -> Dict:
        """Fetch tasks from API."""
        try:
            url = (
                f"{self.config.api_url}/api/v1/internal/tasks"
                f"?connector_id={self.config.connector_id}"
            )

            response = self.session.get(url, timeout=10)
            response.raise_for_status()

            return response.json()
        except requests.RequestException as e:
            return {
                "tasks": [],
                "error": str(e),
            }
    def report_task_result(self, task_id: str, success: bool, result: dict = None, error: str = None):
        """Report task result to API"""
        url = f"{self.config.api_url}/api/v1/internal/tasks/{task_id}/result"
        
        data = {
            "success": success,
            "result": result,
            "error": error
        }
        
        try:
            response = requests.post(url, json=data, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"❌ Failed to report result: {e}")
            return {}
    def close(self):
        """Close the session."""
        self.session.close()
