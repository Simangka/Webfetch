# webfetch

Fetch web pages and convert them to clean markdown.

## Usage

```bash
python webfetch.py <url> [options]
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL to fetch |
| `-o, --output` | string | No | Output file path (default: stdout) |
| `--timeout` | int | No | Request timeout in seconds (default: 30) |
| `--user-agent` | string | No | Custom User-Agent header |
| `--no-links` | flag | No | Strip links from output |

## Returns

Clean markdown content extracted from the webpage.

## Examples

**Fetch and return content:**
```bash
python webfetch.py https://example.com
```

**Fetch and save to file:**
```bash
python webfetch.py https://docs.python.org/3/library/argparse.html -o argparse.md
```

**Fetch with timeout:**
```bash
python webfetch.py https://slow-site.com --timeout 60
```

## Notes

- Automatically removes navigation, headers, footers, scripts, and styles
- Preserves images with alt text
- Links are preserved by default (use `--no-links` to remove)
- Handles HTTP errors gracefully with exit code 1
