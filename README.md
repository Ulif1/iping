# Public IP Reporter

A lightweight Python utility that monitors your machine's public IP address and reports changes to various webhooks, such as Discord or generic HTTP endpoints.

## Features

- **Automated Monitoring**: Periodically checks your public IP at a configurable interval.
- **Change Detection**: Only sends notifications when the detected public IP actually changes.
- **Multi-Source Support**: Fetches IP from multiple sources (e.g., `ifconfig.me`, `ipify.org`) to ensure reliability.
- **Dual Stack Support**: Configurable to monitor either IPv4 or IPv6.
- **Multiple Reporting Destinations**:
    - Generic Webhooks (HTTP POST).
    - Discord Webhooks.
- **Container Ready**: Includes a `Dockerfile` and `docker-compose.yml` for easy deployment.

## Configuration

The application uses `pydantic-settings` to manage configuration via environment variables. You can provide these in a `.env` file in the root directory.

| Variable | Description | Default |
| --- | --- | --- |
| `CHECK_INTERVAL` | How often (in seconds) to check the IP. | `60` |
| `SOURCES` | A list of URLs to check for the public IP. | `["https://ifconfig.me", "https://api.ipify.org"]` |
| `ENABLE_IPV4` | Whether to prefer IPv4 addresses. | `True` |
| `ENABLE_IPV6` | Whether to prefer IPv6 addresses. | `False` |
| `WEBHOOK_URL` | A generic URL for HTTP POST notifications. | `None` |
| `DISCORD_WEBHOOK_URL` | A Discord-specific webhook URL. | `None` |

## Getting Started

### Prerequisites

- Python 3.11+
- `pip`

### Local Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd iping
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your desired configuration:
   ```env
   CHECK_INTERVAL=30
   WEBHOOK_URL=https://example.com/webhook
   DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
   ```

4. Run the application:
   ```bash
   python app/main.py
   ```

### Docker Deployment

1. Create a `.env` file in the project root.
2. Build and run the container:
   ```bash
   docker-compose up --build -d
   ```

## Project Structure

- `app/`
    - `main.py`: Entry point containing the main execution loop.
    - `config.py`: Configuration management using Pydantic.
    - `fetcher.py`: Logic for fetching the public IP from various sources.
    - `reporter.py`: Logic for sending notifications to different platforms.
- `Dockerfile`: Instructions for building the Docker image.
- `docker-compose.yml`: Orchestration for running the service in Docker.
- `requirements.txt`: List of Python dependencies.
