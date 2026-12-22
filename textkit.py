import re


def truncated_slug(text: str, width: int) -> str:
    if width < 1:
        raise ValueError(f"width must be positive, got {width}")
    return slugify(text)[:width].rstrip("-")


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def title_from_slug(slug: str) -> str:
    return " ".join(word.capitalize() for word in slug.split("-"))
