# Grievous Connector - On-Premise Agent

Python-based agent that polls the Grievous API for tasks and communicates connector status.

## Tech Stack

- **Language**: Python 3.11+
- **Dependencies**: requests, schedule
- **Type Hints**: Full type annotations for safety

## Project Structure

```
grievous-connector/
├── connector/
│   ├── __init__.py        # Package initialization
│   ├── main.py            # Main connector class and event loop
│   ├── config.py          # Configuration loader
│   └── api_client.py      # HTTP client for API communication
├── run.py                 # Entry point
├── requirements.txt       # Python dependencies
├── config.example.json    # Configuration template
├── .gitignore            # Git ignore rules
└── README.md
```

## Quick Start

### Prerequisites

- Python 3.11+
- pip

### Installation

1. **Navigate to the connector directory:**
   ```bash
   cd grievous-connector
   ```

2. **Copy and configure:**
   ```bash
   cp config.example.json config.json
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the connector:**
   ```bash
   python run.py
   ```

The connector will start polling the API immediately.

## Configuration

**`config.json`:**
```json
{
  "api_url": "http://localhost:8000",
  "api_key": "demo-api-key-123",
  "connector_id": "conn_demo_001",
  "poll_interval_seconds": 30
}
```

### Configuration Fields

- **`api_url`** (string, required): URL of the Grievous API
  - Example: `http://localhost:8000`
  - For remote: `http://api.example.com`

- **`api_key`** (string, required): API key for authentication
  - Default demo key: `demo-api-key-123`

- **`connector_id`** (string, required): Unique identifier for this connector
  - Default: `conn_demo_001`

- **`poll_interval_seconds`** (integer, optional): Polling interval in seconds
  - Default: `30`
  - Minimum recommended: `10`

## How It Works

### Event Loop

The connector runs an infinite loop that:

1. **Send Heartbeat** - Notifies API that connector is alive
   - Updates `last_heartbeat` timestamp in database
   - Stores heartbeat in Redis with 5-minute expiry

2. **Fetch Tasks** - Retrieves pending tasks from API
   - Gets tasks from `/api/v1/internal/tasks` endpoint

3. **Process Tasks** - Executes each task
   - Handles different task actions
   - Currently supports `HELLO_WORLD` action

4. **Sleep** - Waits for next iteration
   - Duration: `poll_interval_seconds`

### Task Processing

**HELLO_WORLD task:**
```json
{
  "id": "task_hello_world",
  "action": "HELLO_WORLD",
  "payload": {
    "message": "Hello from API task queue!"
  }
}
```

Output:
```
💬 Hello from API task queue!
✨ Hello World task completed!
```

## Usage

### Start the Connector

```bash
python run.py
```

### Example Output

```
==================================================
🚀 Grievous Connector starting...
==================================================
   Connector ID: conn_demo_001
   API URL: http://localhost:8000
   Poll interval: 30s
==================================================

[2024-01-15 10:00:00] Iteration #1
   ✅ Heartbeat sent: Hello from API to Connector!
   📋 Received 1 task(s)
   🔄 Processing task task_hello_world: HELLO_WORLD
      💬 Hello from API task queue!
      ✨ Hello World task completed!

[2024-01-15 10:00:30] Iteration #2
   ✅ Heartbeat sent: Hello from API to Connector!
   📋 No tasks available

[2024-01-15 10:01:00] Iteration #3
   ✅ Heartbeat sent: Hello from API to Connector!
   📋 Received 1 task(s)
   🔄 Processing task task_hello_world: HELLO_WORLD
      💬 Hello from API task queue!
      ✨ Hello World task completed!
```

### Stop the Connector

Press `Ctrl+C` to gracefully shut down:
```bash
✋ Shutting down...
```

## API Endpoints Used

### POST `/api/v1/internal/heartbeat`

Sends connector heartbeat to API.

**Request:**
```
POST /api/v1/internal/heartbeat?connector_id=conn_demo_001&version=0.1.0
```

**Response:**
```json
{
  "status": "received",
  "connector_id": "conn_demo_001",
  "message": "Hello from API to Connector!"
}
```

### GET `/api/v1/internal/tasks`

Fetches tasks for the connector.

**Request:**
```
GET /api/v1/internal/tasks?connector_id=conn_demo_001
```

**Response:**
```json
{
  "tasks": [
    {
      "id": "task_hello_world",
      "action": "HELLO_WORLD",
      "payload": {
        "message": "Hello from API task queue!"
      }
    }
  ]
}
```

## Classes and Functions

### `Config`
Configuration loader that reads and validates `config.json`.

```python
config = Config(config_path="config.json")
print(config.connector_id)  # "conn_demo_001"
```

### `APIClient`
HTTP client for communicating with the API.

```python
client = APIClient(config)
result = client.send_heartbeat(version="0.1.0")
tasks = client.fetch_tasks()
```

### `GrievousConnector`
Main connector class with event loop and task processing.

```python
connector = GrievousConnector(config)
connector.run()  # Start event loop
```

## Troubleshooting

### "Config file not found: config.json"
**Solution:**
```bash
cp config.example.json config.json
```

### "Invalid JSON in config file"
**Solution:**
1. Check JSON syntax (use https://jsonlint.com/)
2. Verify file is valid JSON
3. Recreate from example:
   ```bash
   cp config.example.json config.json
   ```

### "Connection refused" or "Failed to connect"
**Cause**: API is not running
**Solution**:
1. Start the API:
   ```bash
   cd ../grievous-api
   make run
   ```
2. Verify API is running:
   ```bash
   curl http://localhost:8000/health
   ```

### "Missing required field: api_url"
**Cause**: `config.json` is missing or has empty fields
**Solution**: Update `config.json` with correct values

### Connector keeps reconnecting/failing
**Cause**: Network issues or API problems
**Solution**:
1. Check API logs
2. Verify network connectivity:
   ```bash
   ping localhost
   curl http://localhost:8000/health
   ```
3. Increase `poll_interval_seconds` in config
4. Check API is responding to endpoints

## Development

### Adding New Task Types

1. **Extend task processing in `connector/main.py`:**
   ```python
   def _process_task(self, task: dict):
       # ...existing code...
       elif action == "MY_NEW_ACTION":
           # Handle new action
           my_value = payload.get("my_field")
           # Process...
   ```

2. **API returns new task:**
   ```json
   {
     "id": "task_custom",
     "action": "MY_NEW_ACTION",
     "payload": {"my_field": "value"}
   }
   ```

### Type Hints

The connector uses full type hints for better IDE support and error detection:

```python
def send_heartbeat(self, version: str = "0.1.0") -> Dict:
    """Send connector heartbeat to API."""
```

### Error Handling

The connector gracefully handles:
- Network errors (connection refused, timeouts)
- Invalid configuration
- Malformed API responses
- Signal interrupts (Ctrl+C)

## Performance Considerations

### Polling Interval

**Recommended values:**
- Development: `10-30` seconds
- Production: `30-60` seconds
- High-frequency: `5-10` seconds (not recommended without optimization)

### Memory Usage

- Minimal: ~15-20 MB at rest
- Scales linearly with task queue size
- No persistent state or caching

### Network

- One HTTP request per iteration:
  - 1 POST for heartbeat
  - 1 GET for tasks
- Small payload sizes (~200 bytes average)

## Monitoring

### Check Connector Status in API

```bash
# View connector's last heartbeat
curl http://localhost:8000/api/v1/internal/tasks?connector_id=conn_demo_001

# Check in database (requires DB access)
# SELECT * FROM connectors WHERE id = 'conn_demo_001';
```

### Log Output

The connector outputs to console with timestamps:
- ✅ Success indicators
- ❌ Error indicators
- 📋 Task information
- 💬 Task messages

## Next Steps

1. Start the **API** backend in `../grievous-api/`
2. Start the **Dashboard** frontend in `../grievous-dashboard/`
3. See root `README.md` for full system setup

## API Documentation

For full API documentation, start the API and visit:
- Swagger UI: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`
