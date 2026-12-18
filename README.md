# gudlift-registration

## 1. Why

This is a proof of concept (POC) project to show a lightweight version of our competition booking platform. The aim is to keep things as simple as possible and use feedback from users to iterate.

## 2. Getting Started

This project uses the following technologies:

- **Python 3.14**
- **[Flask](https://flask.palletsprojects.com/)**

  Flask allows us to build a lightweight web application by adding only the components we need.

- **[uv](https://docs.astral.sh/uv/)**

  uv is used to manage the Python environment, dependencies and project configuration.

- **[pytest](https://docs.pytest.org/)**

  Used to write and run automated tests.

- **[Ruff](https://docs.astral.sh/ruff/)**

  Used for linting and code formatting.

- **[Selenium](https://www.selenium.dev/)**

  Used for browser automation and end-to-end testing.

- **[Locust](https://locust.io/)**

  Used for load and performance testing.

## 3. Installation

### Prerequisites

- Python 3.14
- uv

See the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) if uv is not installed on your machine.

### Setup

1. Clone the repository and move into the project directory.

2. Install the project dependencies:

   ```bash
   uv sync --all-groups
   ```

   This command automatically creates the virtual environment (`.venv`) and installs all project dependencies, including development and testing tools.

3. Run the application:

   ```bash
   uv run flask --app server run --debug
   ```

   The application will be available at:

   `http://127.0.0.1:5000`

   The `--debug` option enables Flask's debug mode and automatic reloading.

## 4. Current Setup

The application uses [JSON files](https://www.json.org/) as a lightweight alternative to a database.

The main data files are:

- `competitions.json` - List of competitions.
- `clubs.json` - List of clubs and their relevant information. You can check this file to find the email addresses accepted by the application for login.

## 5. Testing

The project uses pytest for automated testing.

Run the test suite:

```bash
uv run pytest
```

Run tests with coverage:

```bash
uv run pytest --cov
```

## 6. Code Quality

Ruff is used to check code quality and formatting.

Check for linting issues:

```bash
uv run ruff check .
```

Check code formatting:

```bash
uv run ruff format --check .
```

Automatically format the code:

```bash
uv run ruff format .
```

## 7. Additional Testing Tools

The project includes additional tools for different testing purposes.

- **Selenium**: browser automation and end-to-end testing.
- **Locust**: load and performance testing.

These tools are installed through their respective uv dependency groups.
