import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    """
    Extrait l'URL YouTube d'un iframe et renvoie le lien youtu.be.
    Retourne None si aucune URL dans un iframe.
    """
    # Regex pour <iframe> avec src YouTube
    pattern = r'<iframe[^>]*\s+src="https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)"'

    match = re.search(pattern, s)
    if not match:
        return None

    video_id = match.group(1)
    return f"https://youtu.be/{video_id}"

if __name__ == "__main__":
    main()
