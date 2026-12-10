# url-shortening-service
A URL shortening API that converts long URLs into short links and tracks the number of visits to each link.
This backend-only project was built for learning purposes and to demonstrate backend development skills.

## Features

- Create, retrieve, update, and delete shortened URLs.
- Redirect visitors using a short code.
- Track and retrieve the number of visits through each short link.

## Requirements
- Python 3.10 or later.
- Flask 3.1 or later.

## Technologies
- Python and Flask for the backend.
- SQLite for data storage.
- pytest for testing.

## Installation

### Clone the repository

```console
git clone https://github.com/maxim092091-eng/url-shortening-service.git
``` 

### Navigate to the project directory

```console
cd url-shortening-service
``` 

### Create a virtual environment

#### Windows (Powershell)

```powershell
py -m venv .venv
```

#### Linux/macOS

```bash
python3 -m venv .venv
```

### Activate the virtual environment

#### Windows (Powershell)

```powershell
.\.venv\Scripts\Activate.ps1
```

#### Linux/macOS

```bash
source .venv/bin/activate
```

### Install the project

```console
python -m pip install .
```

### Configure the data directory

By default, the application stores the SQLite database in a `data` directory derived from the package location. The database file is named `url-shortening-service.sqlite3`.

To store it elsewhere, set `URL_SHORTENING_SERVICE_DATA_PATH` to the directory where the database file should be stored before starting the application. The directory is created automatically if it does not exist. Do not include the database filename in this path.

#### Windows (Powershell)
```PowerShell
$env:URL_SHORTENING_SERVICE_DATA_PATH="<path>"
```

#### Linux/macOS
```bash
export URL_SHORTENING_SERVICE_DATA_PATH="<path>"
```

## Usage

### Run locally

Start the application:

```console
flask --app "url_shortening_service:create_app" run
```

The API is available at:

http://127.0.0.1:5000

### Endpoints

#### Index

`GET /`

Returns API information as JSON.

Example response:

```json
{"message": "URL Shortener API"}
```

#### Redirect

`GET /<short_code>`

Looks up the destination URL for the short code and redirects to it with a `302` status. When the URL is found, the access count is incremented before the redirect. 

If the short code is not found, redirects to `/` and adds the error message as an `error` query parameter. The index endpoint currently ignores this parameter, so the error message is not included in its JSON response.

#### Get URL

`GET /urls/<short_code>`

Returns the destination URL associated with the short code as JSON with status `200`.

Example response (200):
```json
{"url": "https://example.com"}
```

#### Create URL

`POST /urls`

**Accepts a form field named `url`**, generates a short code, and stores the URL and short code. Returns the generated short code as JSON with status `201`.

Example response (201):
```json
{"short_code": "aB3xYz"}
```

#### Update URL

`PATCH /urls/<short_code>`

**Accepts a form field named `url`** and updates the destination URL associated with the short code. Returns status `204` with no response body.

#### Delete URL

`DELETE /urls/<short_code>`

Deletes the URL associated with the short code. Returns status `204` with no response body.

#### Get Access Count

`GET /urls/<short_code>/access-count`

Returns the access count for the short code as JSON with status `200`.

Example response (200):
```json
{"access_count": 3}
```

#### Errors

Invalid or missing `url` form data returns a JSON response with status `400`. URLs must start with `https://`. 

Requests to `/urls/...` endpoints with an unknown short code return a JSON response with status `404`. For `GET /<short_code>`, an unknown code redirects to `/` with an `error` query parameter; the index endpoint does not include this parameter in its JSON response.

Unexpected application errors are logged and return a JSON response with status 500.

Example response (404):
```json
{"error": "Short code not found."}
```

Example response (500):
```json
{"error": "Internal server error"}
```

## Project Structure

```
url-shortening-service/
├── src/url_shortening_service/ 
│   ├── __init__.py     # application factory
│   ├── database.py     # database connection and operations
│   ├── routes/         # API endpoints
│   └── services/       # business logic
├── tests/              # pytest tests
├── pyproject.toml      # project configuration and dependencies
├── README.md
└── LICENSE
```

## Tests

Install pytest:
```console
python -m pip install pytest
```

Run the tests with:

```console
python -m pytest
```

## Reference

This project was built following the [URL Shortening Service](https://roadmap.sh/projects/url-shortening-service) project requirements from Roadmap.sh.

## License

This project is licensed under the MIT License.

## Author

Created by [Maxim](https://github.com/maxim092091-eng)
