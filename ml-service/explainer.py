"""
Explanation engine.
Generates human-readable reasons for why a profile was classified as FAKE or REAL.
"""


def generate_explanation(metrics: dict, prediction: str) -> list[str]:
    """
    Generate a list of explanation strings based on profile metrics.
    Each reason explains a suspicious or trustworthy signal.
    """
    reasons = []

    followers = metrics.get("followers", 0)
    following = metrics.get("following", 0)
    posts = metrics.get("posts", 0)
    ratio = metrics.get("follower_following_ratio", 0)
    has_bio = metrics.get("has_bio", False)
    has_profile_pic = metrics.get("has_profile_pic", False)

    if prediction == "FAKE":
        # Suspicious signals
        if followers < 50:
            reasons.append(f"Very low follower count ({followers})")
        elif followers < 200:
            reasons.append(f"Low follower count ({followers})")

        if following > 2000:
            reasons.append(f"Unusually high following count ({following})")
        elif following > 1000:
            reasons.append(f"High following count ({following})")

        if posts == 0:
            reasons.append("Account has no posts")
        elif posts < 5:
            reasons.append(f"Very few posts ({posts})")

        if not has_bio:
            reasons.append("No bio present — common in fake accounts")

        if not has_profile_pic:
            reasons.append("No profile picture — strong fake indicator")

        if ratio < 0.05:
            reasons.append(f"Suspicious follower-to-following ratio ({ratio:.3f})")
        elif ratio < 0.1:
            reasons.append(f"Low follower-to-following ratio ({ratio:.3f})")

        if not reasons:
            reasons.append("Multiple weak signals combined indicate a fake profile")

    else:
        # Trust signals
        if followers >= 1000:
            reasons.append(f"Strong follower base ({followers:,})")
        elif followers >= 200:
            reasons.append(f"Reasonable follower count ({followers})")

        if posts >= 20:
            reasons.append(f"Active posting history ({posts} posts)")
        elif posts >= 5:
            reasons.append(f"Has posting activity ({posts} posts)")

        if has_bio:
            reasons.append("Bio is present")

        if has_profile_pic:
            reasons.append("Profile picture is set")

        if ratio >= 1.0:
            reasons.append(f"Healthy follower-to-following ratio ({ratio:.2f})")

        if not reasons:
            reasons.append("Profile shows normal activity patterns")

    return reasons
