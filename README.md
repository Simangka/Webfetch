# webfetch

A simple command-line tool to fetch URLs and convert them to clean markdown.

## Features

- Fetch any URL and convert HTML to markdown
- Automatically removes scripts, styles, navigation, headers, and footers
- Preserves links and images
- Customizable timeout and user-agent
- Output to file or stdout

## Installation

```bash
pip install -r requirements.txt
```

Or install dependencies directly:

```bash
pip install requests html2text beautifulsoup4
```

## Usage

### Basic usage

```bash
python webfetch.py https://example.com
```

### Save to file

```bash
python webfetch.py https://example.com -o output.md
```

### Custom timeout (in seconds)

```bash
python webfetch.py https://example.com --timeout 60
```

### Custom User-Agent

```bash
python webfetch.py https://example.com --user-agent "MyBot/1.0"
```

### Remove links from output

```bash
python webfetch.py https://example.com --no-links
```

## Options

| Option | Description |
|--------|-------------|
| `url` | URL to fetch (required) |
| `-o, --output FILE` | Output file (default: stdout) |
| `--timeout SECONDS` | Request timeout (default: 30) |
| `--user-agent STRING` | Custom User-Agent string |
| `--no-links` | Remove links from output |
| `--version` | Show version number |

## Examples

```bash
# Fetch and print to console
python webfetch.py https://python.org

# Fetch and save to file
python webfetch.py https://python.org -o python-docs.md

# Fetch with custom settings
python webfetch.py https://example.com --timeout 60 --user-agent "MyCrawler/1.0" -o page.md
```

## License

MIT
