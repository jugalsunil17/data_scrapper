import urllib.request
import re
import ssl

# Ignore SSL errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE


def find_names(url, company_name):
    print(f"--- Analyzing {company_name} ({url}) ---")
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
            content = response.read().decode("utf-8", errors="ignore")

        # Keywords to search for
        keywords = [
            "Recruiter",
            "Talent Acquisition",
            "HR",
            "Human Resources",
            "人事",
            "採用",
            "担当",
            "Interview",
            "Member",
            "People",
        ]

        # Clean HTML tags roughly
        text = re.sub(r"<[^>]+>", "\n", content)

        found = False
        for line in text.split("\n"):
            line = line.strip()
            if not line:
                continue

            for kw in keywords:
                if kw.lower() in line.lower():
                    if len(line) < 100:  # Slightly larger buffer
                        print(f"Match [{kw}]: {line}")
                        found = True

        if not found:
            print("No direct keyword matches found in text.")

        # Look for JSON name fields specifically
        if "exawizards" in url or "octopus" in url:
            matches = re.findall(r'"name":"([^"]+)"', content)
            for m in matches[:30]:
                print(f"JSON Name: {m}")

    except Exception as e:
        print(f"Error fetching {url}: {e}")


# Target URLs
find_names("https://recruit.exawizards.com/casual-meeting", "ExaWizards Casual Meeting")
find_names("https://recruit.exawizards.com/hr", "ExaWizards HR")
find_names("https://octopusenergy.co.jp/career", "TG Octopus Energy")
find_names("https://kraken.tech/about", "Kraken Technologies")
