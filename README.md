# 🚀 FastAPI Application Template

A basic FastAPI application template with Docker support for development, debugging, and production.

## 📋 Table of Contents

- [Initial Setup](#initial-setup)
  - [Python Environment](#python-environment)
  - [Pre-commit Hooks](#pre-commit-hooks)
- [Quick Start](#quick-start)
  - [Run Locally](#run-locally)
  - [Run with Docker](#run-with-docker)
  - [Google Service Account Configuration](#google-service-account-configuration)
  - [Environment Variables Configuration](#environment-variables-configuration)
- [Debugging with VS Code](#debugging-with-vs-code)

## 🛠️ Initial Setup

### 🐍 Python Environment

Create a virtual environment with a specific Python version to avoid library errors in VS Code:

```bash
# Create a virtual environment with a specific Python version
uv venv

# Install dependencies
uv sync
```

### 🔍 Pre-commit Hooks

Activate pre-commit hooks to ensure code quality before each commit:

```bash
uv run pre-commit install
```

## 🚀 Quick Start

### 💻 Run Locally

After completing the initial setup (Python environment and pre-commit hooks), you can run the application locally:

#### Option 1: Using FastAPI dev server (recommended for development)

```bash
# Run with FastAPI dev server (includes auto-reload and better error messages)
uv run fastapi dev
```

#### Option 2: Using uvicorn directly

```bash
# Run the application
uv run uvicorn app.main:app --reload
```

Access the API at [http://localhost:8000](http://localhost:8000) or the docs at [http://localhost:8000/docs](http://localhost:8000/docs)

### 🐳 Run with Docker

```bash
docker compose up -d
```

### 🔐 Google Service Account Configuration

If your application needs to use a Google Service Account:

1. Place your service account JSON file in the project root or a `secrets/` directory with the specified filename.

2. Uncomment the relevant lines in `dockerfile.local` or `dockerfile.debug`:

```dockerfile
# COPY secrets/credentials.json /tmp/
# ENV GOOGLE_APPLICATION_CREDENTIALS=/tmp/credentials.json
```

> 📝 **Note:** For environments like Google Cloud Run (CR), these lines are not necessary as Google assigns the SA by default to the container.

### ⚙️ Environment Variables Configuration

1. Create a `.env` file in the project root:

    > 💡 **Note:** You can also set the environment file for `uv` by running:

    ```bash
    export UV_ENV_FILE=.env
    ```

    > This is useful for setting Google credentials and other environment variables that `uv` can automatically load.

    ```.env
    # Database connection
    DATABASE_URL=postgresql://user:password@db:5432/dbname
    POSTGRES_USER=user
    POSTGRES_PASSWORD=password
    POSTGRES_DB=dbname

    # API configuration
    API_KEY=your_secret_key_here
    DEBUG=True
    LOG_LEVEL=INFO
    ENVIRONMENT=dev
    ```

    > ⚠️ **Important:** Make sure to never commit your `.env` file to version control. Add it to your `.gitignore` file.

2. Uncomment the `env_file` section in the `docker-compose.yml` file:

    ```yaml
    services:
      api-template:
        build:
          context: ./
          dockerfile: dockerfiles/dockerfile.local
        image: api-template:latest
        container_name: template
        env_file:  # Uncomment this line
          - .env   # Uncomment this line
        volumes:
          - ./app:/src/app
          - api_data:/data
        ports:
          - 8080:8080
        networks:
          - api_network
    ```

3. Run with docker-compose:

    ```bash
    docker compose up -d
    ```

## 🐞 Debugging with VS Code

To debug your FastAPI application using VS Code's remote debugging capabilities:

1. Make sure the debug service is uncommented in your docker-compose.yml file.

   > 💡 **Tip:** Look for the commented `api-template-debug` section and remove the `#` symbols.

2. Create a `.vscode/launch.json` file in your project with the following configuration:

    **Option 1**: Create the file manually with this content:

    ```json
    {
      "version": "0.2.0",
      "configurations": [
        {
          "name": "Python: Remote Attach",
          "type": "python",
          "request": "attach",
          "connect": {
            "host": "localhost",
            "port": 5678
          },
          "pathMappings": [
            {
              "localRoot": "${workspaceFolder}/app",
              "remoteRoot": "/src/app"
            }
          ]
        }
      ]
    }
    ```

   **Option 2**: Create through VS Code interface:

   - Press `Ctrl+Shift+D` to open the Run and Debug sidebar
   - Click on "create a launch.json file" link
   - Select "Python" from the dropdown
   - Choose "Remote Attach" configuration
   - Edit the generated file to match the pathMappings shown above

3. Set breakpoints in your code.

4. Go to the Run and Debug view in VS Code (Ctrl+Shift+D), select "Python: Remote Attach" from the dropdown, and press the green play button or F5.

5. Access your API at [http://localhost:8081](http://localhost:8081) to trigger your breakpoints.

The debugger will stop at your breakpoints, allowing you to inspect variables, step through code, and troubleshoot issues.

---

## 📝 Additional Notes

- 🔄 **Hot Reload**: The development configuration includes hot reloading, so your changes to code will be reflected immediately.
- 🔒 **Security**: Remember that the dockerfiles follow best practices for security by running the application as a non-root user.
- 🔧 **Customization**: Feel free to modify the dockerfiles to add any additional dependencies or configurations specific to your project.
- ⚡ **Fast Dependencies**: This project uses `uv` for dependency management, which is significantly faster than traditional Python package managers.

> 💼 **For Production**: Make sure to review and adjust the production dockerfile settings before deploying to production environments.
