"""
Training script for the Fake Instagram Profile Detection model.
Generates synthetic training data with realistic distributions and trains a RandomForestClassifier.

Usage:
    python train_model.py
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


def generate_synthetic_data(n_samples: int = 2000) -> pd.DataFrame:
    """
    Generate synthetic training data with realistic Instagram profile distributions.
    Label: 0 = REAL, 1 = FAKE
    """
    np.random.seed(42)
    data = []

    n_fake = n_samples // 2
    n_real = n_samples - n_fake

    # --- Generate FAKE profiles ---
    for _ in range(n_fake):
        followers = int(np.random.exponential(scale=30))  # Mostly low
        following = int(np.random.uniform(200, 7500))       # High following
        posts = int(np.random.exponential(scale=1.5))       # Very few posts
        has_bio = int(np.random.random() < 0.15)             # Rarely have bio
        has_profile_pic = int(np.random.random() < 0.25)     # Rarely have pic
        ratio = round(followers / max(following, 1), 4)

        data.append({
            "followers": max(followers, 0),
            "following": max(following, 0),
            "posts": max(posts, 0),
            "follower_following_ratio": ratio,
            "has_bio": has_bio,
            "has_profile_pic": has_profile_pic,
            "label": 1,  # FAKE
        })

    # --- Generate REAL profiles ---
    for _ in range(n_real):
        followers = int(np.random.lognormal(mean=6, sigma=1.5))  # Wide range
        following = int(np.random.lognormal(mean=5.5, sigma=1.0))
        posts = int(np.random.lognormal(mean=3, sigma=1.2))
        has_bio = int(np.random.random() < 0.85)
        has_profile_pic = int(np.random.random() < 0.95)
        ratio = round(followers / max(following, 1), 4)

        data.append({
            "followers": max(followers, 0),
            "following": max(following, 0),
            "posts": max(posts, 0),
            "follower_following_ratio": ratio,
            "has_bio": has_bio,
            "has_profile_pic": has_profile_pic,
            "label": 0,  # REAL
        })

    df = pd.DataFrame(data)
    return df


def train():
    """Train the RandomForest model and save it."""
    print("=" * 60)
    print("  Fake Instagram Profile Detection — Model Training")
    print("=" * 60)

    # Generate data
    print("\n📊 Generating synthetic training data...")
    df = generate_synthetic_data(2000)

    # Save training data for reference
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)
    data_path = os.path.join(data_dir, "training_data.csv")
    df.to_csv(data_path, index=False)
    print(f"   Saved training data to {data_path}")
    print(f"   Total samples: {len(df)} (Real: {(df.label == 0).sum()}, Fake: {(df.label == 1).sum()})")

    # Features and labels
    feature_cols = [
        "followers", "following", "posts",
        "follower_following_ratio", "has_bio", "has_profile_pic",
    ]
    X = df[feature_cols].values
    y = df["label"].values

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n   Train: {len(X_train)} | Test: {len(X_test)}")

    # Train model
    print("\n🤖 Training RandomForestClassifier...")
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"\n✅ Model Accuracy: {accuracy:.4f}")
    print("\n📋 Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["REAL", "FAKE"]))

    # Feature importance
    importances = model.feature_importances_
    print("🔍 Feature Importances:")
    for name, imp in sorted(zip(feature_cols, importances), key=lambda x: -x[1]):
        bar = "█" * int(imp * 40)
        print(f"   {name:30s} {imp:.4f}  {bar}")

    # Save model
    model_dir = os.path.join(os.path.dirname(__file__), "model")
    os.makedirs(model_dir, exist_ok=True)
    model_path = os.path.join(model_dir, "fake_profile_model.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    print(f"\n💾 Model saved to {model_path}")

    print("\n" + "=" * 60)
    print("  Training complete! You can now run the Flask app.")
    print("=" * 60)


if __name__ == "__main__":
    train()
