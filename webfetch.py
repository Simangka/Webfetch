#!/usr/bin/env python3
"""
webfetch - Fetch URLs and convert to clean markdown
"""

import argparse
import sys
import requests
import html2text
from bs4 import BeautifulSoup


def clean_html(html_content: str, remove_scripts: bool = True) -> str:
    soup = BeautifulSoup(html_content, "html.parser")

    if remove_scripts:
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

    for tag in soup.find_all(["a", "img", "video", "iframe"]):
        if tag.name == "a" and tag.get("href"):
            tag.attrs = {"href": tag["href"]}
        elif tag.name == "img" and tag.get("src"):
            tag.attrs = {"src": tag["src"], "alt": tag.get("alt", "")}
        else:
            tag.decompose()

    return str(soup)


def fetch_url(
    url: str,
    timeout: int = 30,
    user_agent: str = None,
    keep_links: bool = True,
) -> str:
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
    }

    if user_agent:
        headers["User-Agent"] = user_agent
    else:
        headers["User-Agent"] = "Mozilla/5.0 (compatible; webfetch/1.0)"

    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print(f"Error: Request timed out after {timeout} seconds", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print(f"Error: Failed to connect to {url}", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(
            f"Error: HTTP {e.response.status_code} - {e.response.reason}",
            file=sys.stderr,
        )
        sys.exit(1)

    html_content = response.text
    cleaned_html = clean_html(html_content)

    converter = html2text.HTML2Text()
    converter.ignore_links = not keep_links
    converter.ignore_images = False
    converter.ignore_emphasis = False
    converter.body_width = 0
    converter.unicode_snob = True
    converter.skip_internal_links = False

    markdown = converter.handle(cleaned_html)

    return markdown.strip()


def main():
    parser = argparse.ArgumentParser(
        description="Fetch a URL and convert to clean markdown",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  webfetch https://example.com
  webfetch https://example.com -o output.md
  webfetch https://example.com --timeout 60 --user-agent "MyBot/1.0"
  webfetch https://example.com --no-links
        """,
    )

    parser.add_argument("url", help="URL to fetch")
    parser.add_argument(
        "-o",
        "--output",
        help="Output file (default: stdout)",
        metavar="FILE",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Request timeout in seconds (default: 30)",
    )
    parser.add_argument(
        "--user-agent",
        help="Custom User-Agent string",
    )
    parser.add_argument(
        "--no-links",
        action="store_true",
        help="Remove links from output",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="webfetch 1.0.0",
    )

    args = parser.parse_args()

    markdown = fetch_url(
        url=args.url,
        timeout=args.timeout,
        user_agent=args.user_agent,
        keep_links=not args.no_links,
    )

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(markdown)
        print(f"Saved to {args.output}", file=sys.stderr)
    else:
        print(markdown)


if __name__ == "__main__":
    main()
