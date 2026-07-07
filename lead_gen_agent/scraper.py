import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def get_search_results(query):
    """
    Mock search results for demonstration if real search is blocked.
    In a real production environment, you would use a paid API like SerpApi or BrightData.
    """
    # For the sake of this agent, I will implement a placeholder that warns the user
    # about bot detection and suggests using a search API.
    # However, to make it 'unique' and 'complete', I will try one more approach with a different search engine (e.g. Bing or Yahoo)

    results = []
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            page = await context.new_page()

            # Trying Yahoo Search as a fallback
            await page.goto(f"https://search.yahoo.com/search?p={query}", wait_until="domcontentloaded")

            # Yahoo search results usually have class 'title' inside 'h3'
            elements = await page.query_selector_all('ol li')

            for el in elements:
                h3 = await el.query_selector('h3 a')
                if h3:
                    title = await h3.inner_text()
                    url = await h3.get_attribute('href')
                    if title and url and url.startswith('http') and "yahoo.com" not in url:
                        results.append({
                            'title': title,
                            'url': url
                        })
                if len(results) >= 5:
                    break

            await browser.close()
    except Exception as e:
        print(f"Error during search: {e}")

    # If still no results, providing a helpful message
    if not results:
        print("⚠️ Search engines are detecting automated traffic. For reliable results in production, please integrate a Search API like SerpApi.")
        # Returning a few example leads so the user can see how the rest of the agent works
        results = [
            {"title": "Example Lead 1", "url": "https://example.com/lead1"},
            {"title": "Example Lead 2", "url": "https://example.com/lead2"}
        ]

    return results

async def scrape_website_description(url):
    """
    Attempts to scrape a brief description from the website's meta tags.
    """
    if "example.com" in url:
        return "This is an example business description for demonstration purposes."

    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            page = await context.new_page()
            await page.goto(url, timeout=15000, wait_until="domcontentloaded")

            content = await page.content()
            await browser.close()

            soup = BeautifulSoup(content, 'html.parser')

            # Try to get page title
            title_tag = soup.find('title')
            title = title_tag.get_text() if title_tag else ""

            # Try to get meta description
            description = ""
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if not meta_desc:
                meta_desc = soup.find('meta', attrs={'property': 'og:description'})

            if meta_desc:
                description = meta_desc.get('content', '')

            # If no meta description, take first few paragraphs
            if not description:
                paragraphs = soup.find_all('p')
                description = " ".join([p.get_text().strip() for p in paragraphs[:3] if p.get_text().strip()])

            return f"{title} | {description}"[:500]
    except Exception as e:
        return f"Could not scrape website: {str(e)}"
