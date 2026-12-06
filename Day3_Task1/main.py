import asyncio
import aiohttp
import json
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime


# Project directories
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"

# Sample API URLs
API_URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]


def validate_url(url):
    """Validate an HTTP or HTTPS URL."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL cannot be empty.")

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid URL: {url}")

    return True


async def download_resource(session, url):
    """Download one JSON resource asynchronously."""

    try:
        validate_url(url)

        async with session.get(url) as response:

            if response.status != 200:
                return {
                    "url": url,
                    "status": "failed",
                    "error": f"HTTP Error: {response.status}"
                }

            data = await response.json()

            if not isinstance(data, dict):
                return {
                    "url": url,
                    "status": "failed",
                    "error": "Invalid JSON response."
                }

            return {
                "url": url,
                "status": "success",
                "data": data
            }

    except (aiohttp.ClientError, asyncio.TimeoutError, ValueError) as error:
        return {
            "url": url,
            "status": "failed",
            "error": str(error)
        }


async def download_all(urls):
    """Download multiple resources concurrently."""

    timeout = aiohttp.ClientTimeout(total=20)

    async with aiohttp.ClientSession(timeout=timeout) as session:

        tasks = [
            download_resource(session, url)
            for url in urls
        ]

        results = await asyncio.gather(*tasks)

    return results


def save_results(results):
    """Save downloaded resources and audit report."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    successful = 0
    failed = 0

    for index, result in enumerate(results, start=1):

        if result["status"] == "success":

            successful += 1

            file_path = OUTPUT_DIR / f"resource_{index}.json"

            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(result["data"], file, indent=4)

        else:
            failed += 1

    report_path = OUTPUT_DIR / "audit_summary.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("ASYNC DOWNLOAD AUDIT REPORT\n")
        file.write("=" * 35 + "\n")
        file.write(f"Date: {datetime.now()}\n")
        file.write(f"Total URLs: {len(results)}\n")
        file.write(f"Successful downloads: {successful}\n")
        file.write(f"Failed downloads: {failed}\n\n")

        for result in results:
            file.write(f"URL: {result['url']}\n")
            file.write(f"Status: {result['status']}\n")

            if result["status"] == "failed":
                file.write(f"Error: {result['error']}\n")

            file.write("-" * 35 + "\n")

    print("\nDownload Summary")
    print("=" * 35)
    print(f"Total URLs: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Output folder: {OUTPUT_DIR}")


async def main():

    print("Starting asynchronous downloads...")

    results = await download_all(API_URLS)

    save_results(results)

    print("\nAll download operations completed!")


if __name__ == "__main__":
    asyncio.run(main())