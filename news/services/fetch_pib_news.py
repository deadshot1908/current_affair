import requests
from bs4 import BeautifulSoup
from newspaper import Article
from urllib.parse import urljoin
import re



def get_pib_prids(lan="En",limit=10):
    PIB_LISTING_URL = "https://www.pib.gov.in/indexd.aspx?reg=3&lang="
    print("Fetching PIB listing page...")
    if lan == "Hi":
        PIB_LISTING_URL = PIB_LISTING_URL + "2"
    else:
        PIB_LISTING_URL = PIB_LISTING_URL + "1"


    response = requests.get(
        PIB_LISTING_URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=10
    )

    soup = BeautifulSoup(response.text, "html.parser")

    html_text = soup.prettify()

    # find all PRID values using regex
    prids = set(re.findall(r"PRID=\d+", html_text))

    print(f"Found {len(prids)} articles")
    print(prids)

    return prids


def fetch_pib_article(prid):
    url = f"https://pib.gov.in/PressReleasePage.aspx?{prid}"

    HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://pib.gov.in/",
}

    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # 🔹 MAIN CONTAINER
    container = soup.find("div", class_="innner-page-main-about-us-content-right-part")
    if not container:
        raise Exception("Main PIB container not found")

    # 🔹 MINISTRY
    ministry_tag = container.find("div", id="MinistryName")
    ministry = ministry_tag.get_text(strip=True) if ministry_tag else None

    # 🔹 TITLE
    title_tag = container.find("h2", id="Titleh2")
    title = title_tag.get_text(strip=True) if title_tag else None

    # 🔹 DATE
    date_tag = container.find("div", id="PrDateTime")
    date_text = date_tag.get_text(" ", strip=True) if date_tag else None

    # 🔹 IMAGE EXTRACTION (SKIP LOGOS)
    image_url = None

    all_images = container.find_all("img")

    for img in all_images:
        src = img.get("src", "")

        if not src:
            continue

        # ❌ Skip Azadi logo and other known static images
        if "ph202183101.png" in src:
            continue

        # ❌ Skip very small images (icons, bullets)
        if img.get("width") and int(img.get("width")) < 100:
            continue

        # ✅ First valid image
        image_url = src
        break


    # 🔹 CONTENT (all <p> tags inside container)
    paragraphs = container.find_all("p")
    content_parts = []

    for p in paragraphs:
        text = p.get_text(" ", strip=True)
        if len(text) > 30:  # ignore empty / decorative lines
            content_parts.append(text)

    content = "\n\n".join(content_parts)

    if not title or not content:
        raise Exception("Failed to extract PIB article fields")

    return {
        "prid": prid,
        "title": title,
        "date_raw": date_text,
        "content": content,
        "image_url": image_url,
        "url": url,
        "ministry":ministry,
    }
