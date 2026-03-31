"""
Feature engineering module.
Transforms raw Instagram profile data into ML-ready features.
"""

import numpy as np

# Feature order must match training data
FEATURE_NAMES = [
    "followers",
    "following",
    "posts",
    "follower_following_ratio",
    "has_bio",
    "has_profile_pic",
]


def engineer_features(profile_data: dict) -> np.ndarray:
    """
    Extract and engineer features from raw profile data.
    Returns a numpy array of shape (1, n_features) for model prediction.
    """
    followers = int(profile_data.get("followers", 0))
    following = int(profile_data.get("following", 0))
    posts = int(profile_data.get("posts", 0))

    # Follower-following ratio (avoid division by zero)
    follower_following_ratio = round(followers / max(following, 1), 4)

    # Binary features
    bio = profile_data.get("bio", "")
    has_bio = 1 if bio and len(bio.strip()) > 0 else 0
    has_profile_pic = 1 if profile_data.get("has_profile_pic", False) else 0

    features = np.array(
        [[followers, following, posts, follower_following_ratio, has_bio, has_profile_pic]],
        dtype=np.float64,
    )

    return features


def get_metrics(profile_data: dict) -> dict:
    """
    Return human-readable metrics dict from profile data.
    """
    followers = int(profile_data.get("followers", 0))
    following = int(profile_data.get("following", 0))
    posts = int(profile_data.get("posts", 0))
    follower_following_ratio = round(followers / max(following, 1), 4)

    return {
        "followers": followers,
        "following": following,
        "posts": posts,
        "follower_following_ratio": follower_following_ratio,
        "has_bio": bool(profile_data.get("bio", "").strip()),
        "has_profile_pic": bool(profile_data.get("has_profile_pic", False)),
    }
