import json
import sys
from pathlib import Path
from typing import Optional


class Config:
    """Configuration loader for the connector."""

    def __init__(self, config_path: str = "config.json"):
        self.api_url: Optional[str] = None
        self.api_key: Optional[str] = None
        self.connector_id: Optional[str] = None
        self.poll_interval_seconds: int = 30

        self.load(config_path)

    def load(self, config_path: str):
        """Load configuration from JSON file."""
        try:
            with open(config_path, "r") as f:
                config_data = json.load(f)

            self.api_url = config_data.get("api_url")
            self.api_key = config_data.get("api_key")
            self.connector_id = config_data.get("connector_id")
            self.poll_interval_seconds = config_data.get("poll_interval_seconds", 30)

            self.validate()
        except FileNotFoundError:
            print(f"❌ Config file not found: {config_path}")
            print(f"   Create it using: cp config.example.json config.json")
            sys.exit(1)
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON in config file: {config_path}")
            sys.exit(1)

    def validate(self):
        """Validate required configuration fields."""
        errors = []

        if not self.api_url:
            errors.append("Missing required field: api_url")
        if not self.api_key:
            errors.append("Missing required field: api_key")
        if not self.connector_id:
            errors.append("Missing required field: connector_id")

        if errors:
            print("❌ Configuration validation failed:")
            for error in errors:
                print(f"   - {error}")
            sys.exit(1)

    def __repr__(self):
        return (
            f"Config(api_url={self.api_url}, "
            f"connector_id={self.connector_id}, "
            f"poll_interval={self.poll_interval_seconds}s)"
        )
