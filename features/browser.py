import webbrowser
from urllib.parse import quote_plus


def search_google(query):

    if not query.strip():
        return "What should I search for?"

    search_url = f"https://www.google.com/search?q={quote_plus(query)}"

    webbrowser.open_new_tab(search_url)

    return f"Searching Google for {query}"


def open_website(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    webbrowser.open_new_tab(url)

    return f"Opening {url}"