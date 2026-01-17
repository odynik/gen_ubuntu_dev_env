# Ubuntu Dev Container - PySpark Development Environment

This is a Docker-based development environment for PySpark applications with hot-reload capabilities. Any changes you make to the Python code on your host machine are immediately available in the container.

## Prerequisites

- Docker and Docker Compose installed
- Visual Studio Code (optional, for seamless container integration)
- VS Code Dev Containers extension (optional)

## Setup & Configuration

### 1. Build the Docker Image

From the `ubuntu_dev` directory, run:

```powershell
docker-compose build
```

This command:
- Reads the `Dockerfile` configuration
- Installs Java 17, Python 3, PySpark, and other development tools
- Creates the Docker image tagged as `ubuntu-dev`

### 2. Start the Docker Container

Run the following command to start the container:

```powershell
docker-compose up -d
```

Or to run in the foreground (see logs):

```powershell
docker-compose up
```

The container will start with:
- SSH access on port 2222 (root:root)
- Spark Web UI on port 4040
- Jupyter/app port on port 8080
- `/workspace` directory mounted to your local `./src` folder

## Connecting to the Container

### Option 1: VS Code Dev Containers (Recommended)

1. Install the **Dev Containers** extension in VS Code
2. Open Command Palette (`Ctrl+Shift+P`)
3. Run **"Dev Containers: Attach to Running Container"**
4. Select `ubuntu-dev` from the list
5. A new VS Code window opens with full terminal access inside the container

### Option 2: Docker CLI Terminal

Open a terminal in your container:

```powershell
docker exec -it ubuntu-dev bash
```

### Option 3: SSH Connection

Connect via SSH on port 2222:

```powershell
ssh -p 2222 root@localhost
# Password: root
```

## Running main.py

### From Container Terminal

If you're connected to the container:

```bash
python3 /workspace/main.py
```

### From Host Machine

Run the Python script directly in the container:

```powershell
docker exec -it ubuntu-dev python3 /workspace/main.py
```

## Development Workflow

### Hot-Reload Development Flow

The beauty of this setup is that code changes sync automatically:

1. **Edit on Host**: Modify Python files in `ubuntu_dev/src/` on your local machine
2. **Automatic Sync**: Docker volumes mount `./src:/workspace` automatically
3. **Changes Appear in Container**: Your edits are immediately available in `/workspace` inside the container
4. **No Rebuild Needed**: Just run the script again to see your changes

**Example Workflow:**

```
1. Edit src/main.py locally in VS Code
   ↓
2. Changes sync to container's /workspace/main.py
   ↓
3. Run: docker exec -it ubuntu-dev python3 /workspace/main.py
   ↓
4. See updated output with your changes
```

### Using VS Code Dev Containers for Full IDE Experience

For the best development experience:

1. Connect via "Attach to Running Container"
2. Open `/workspace` as your workspace folder
3. Edit files directly in the container environment
4. Open an integrated terminal (`Ctrl+` `` ` ``)
5. Run Python scripts directly in the terminal
6. Changes are instantly available (same as hot-reload)

## Common Commands

| Command | Purpose |
|---------|---------|
| `docker-compose up -d` | Start container in background |
| `docker-compose down` | Stop and remove container |
| `docker-compose build` | Rebuild image after Dockerfile changes |
| `docker ps` | List running containers |
| `docker exec -it ubuntu-dev bash` | Open terminal in container |
| `docker logs ubuntu-dev` | View container logs |
| `docker-compose logs -f` | Follow logs in real-time |

## Environment Details

- **Base Image**: Ubuntu 22.04
- **Java**: OpenJDK 17 (required for PySpark)
- **Python**: Python 3 with pip
- **PySpark**: Latest version via pip
- **Other Tools**: curl, wget, ssh, nano, net-tools, iputils-ping

## Troubleshooting

**Container won't start:**
```powershell
docker-compose logs
```

**Changes not appearing:**
- Ensure the container is running: `docker ps`
- Verify volume mount: `docker inspect ubuntu-dev | findstr -A 5 "Mounts"`
- Restart container: `docker-compose restart`

**Permission issues:**
```powershell
docker exec -it ubuntu-dev chmod 755 /workspace
```

**Port conflicts:**
Edit `docker-compose.yaml` to use different host ports (e.g., `2223:22` instead of `2222:22`)
