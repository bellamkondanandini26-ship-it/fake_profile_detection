"""
Instagram profile data scraper.
Uses instaloader for real scraping, with a mock fallback for development.
"""

import re
import os
import random
import logging
import instaloader

logger = logging.getLogger(__name__)


def extract_username(url: str) -> str:
    """Extract Instagram username from a URL or plain username string."""
    url = url.strip().rstrip("/")

    # Match instagram.com/username patterns
    patterns = [
        r"(?:https?://)?(?:www\.)?instagram\.com/([A-Za-z0-9_.]+)/?",
        r"^([A-Za-z0-9_.]+)$",  # Plain username
    ]

    for pattern in patterns:
        match = re.match(pattern, url)
        if match:
            username = match.group(1)
            # Filter out reserved paths
            reserved = {"p", "reel", "stories", "explore", "accounts", "direct", "tv"}
            if username.lower() not in reserved:
                return username

    raise ValueError(f"Could not extract a valid username from: {url}")


def fetch_profile_data(username: str) -> dict:
    """
    Fetch Instagram profile data.
    Uses mock data if USE_MOCK env var is set to 'true'.
    """
    use_mock = os.environ.get("USE_MOCK", "true").lower() == "true"

    if use_mock:
        logger.info(f"Using MOCK data for @{username}")
        return _mock_profile(username)

    return _real_fetch(username)


def _real_fetch(username: str) -> dict:
    """Fetch real Instagram profile data using instaloader."""
    logger.info(f"Fetching real Instagram data for @{username}")

    loader = instaloader.Instaloader(
        download_pictures=False,
        download_videos=False,
        download_video_thumbnails=False,
        download_geotags=False,
        download_comments=False,
        save_metadata=False,
        compress_json=False,
        quiet=True,
    )

    # Optional login for better access
    insta_user = os.environ.get("INSTA_USERNAME")
    insta_pass = os.environ.get("INSTA_PASSWORD")
    if insta_user and insta_pass:
        try:
            loader.login(insta_user, insta_pass)
            logger.info("Logged in to Instagram successfully")
        except Exception as e:
            logger.warning(f"Instagram login failed: {e}. Continuing without login.")

    try:
        profile = instaloader.Profile.from_username(loader.context, username)

        return {
            "username": profile.username,
            "followers": profile.followers,
            "following": profile.followees,
            "posts": profile.mediacount,
            "bio": profile.biography or "",
            "has_profile_pic": not profile.is_private or profile.profile_pic_url != "",
            "is_private": profile.is_private,
            "full_name": profile.full_name or "",
            "is_verified": profile.is_verified,
            "external_url": profile.external_url or "",
        }

    except instaloader.exceptions.ProfileNotExistsException:
        raise ValueError(f"Profile @{username} does not exist.")
    except instaloader.exceptions.ConnectionException as e:
        raise ConnectionError(f"Could not connect to Instagram: {e}")
    except Exception as e:
        logger.error(f"Error fetching profile: {e}")
        raise RuntimeError(f"Failed to fetch Instagram data: {e}")


def _mock_profile(username: str) -> dict:
    """
    Generate mock profile data based on username hash for consistent results.
    Some usernames will produce 'fake-like' profiles, others 'real-like'.
    """
    seed = sum(ord(c) for c in username)
    rng = random.Random(seed)

    # Decide if this mock should look fake or real (50/50 based on seed)
    looks_fake = seed % 2 == 0

    if looks_fake:
        followers = rng.randint(0, 150)
        following = rng.randint(500, 5000)
        posts = rng.randint(0, 3)
        has_bio = rng.random() < 0.2
        has_profile_pic = rng.random() < 0.3
    else:
        followers = rng.randint(200, 50000)
        following = rng.randint(100, 2000)
        posts = rng.randint(10, 500)
        has_bio = rng.random() < 0.9
        has_profile_pic = rng.random() < 0.95

    return {
        "username": username,
        "followers": followers,
        "following": following,
        "posts": posts,
        "bio": f"Hi, I'm {username}!" if has_bio else "",
        "has_profile_pic": has_profile_pic,
        "is_private": False,
        "full_name": username.replace(".", " ").title() if has_bio else "",
        "is_verified": False,
        "external_url": "",
    }
