export default function MetricsChart({ metrics }) {
  const {
    followers = 0,
    following = 0,
    posts = 0,
    follower_following_ratio = 0,
    has_bio = false,
    has_profile_pic = false,
  } = metrics;

  // Compute bar widths (normalized to reasonable maxima)
  const followerWidth = Math.min((followers / 10000) * 100, 100);
  const followingWidth = Math.min((following / 5000) * 100, 100);
  const postsWidth = Math.min((posts / 500) * 100, 100);
  const ratioWidth = Math.min((follower_following_ratio / 5) * 100, 100);

  const formatNumber = (n) => {
    if (n >= 1000000) return (n / 1000000).toFixed(1) + 'M';
    if (n >= 1000) return (n / 1000).toFixed(1) + 'K';
    return n.toString();
  };

  return (
    <div className="metrics" id="metrics-section">
      <div className="metrics__inner glass-card">
        <h3 className="metrics__title">📊 Profile Metrics</h3>
        <div className="metrics__grid">
          {/* Followers */}
          <div className="metric-item">
            <div className="metric-item__header">
              <span className="metric-item__label">Followers</span>
              <span className="metric-item__value">{formatNumber(followers)}</span>
            </div>
            <div className="metric-item__bar-track">
              <div
                className="metric-item__bar-fill metric-item__bar-fill--purple"
                style={{ width: `${followerWidth}%` }}
              />
            </div>
          </div>

          {/* Following */}
          <div className="metric-item">
            <div className="metric-item__header">
              <span className="metric-item__label">Following</span>
              <span className="metric-item__value">{formatNumber(following)}</span>
            </div>
            <div className="metric-item__bar-track">
              <div
                className="metric-item__bar-fill metric-item__bar-fill--cyan"
                style={{ width: `${followingWidth}%` }}
              />
            </div>
          </div>

          {/* Posts */}
          <div className="metric-item">
            <div className="metric-item__header">
              <span className="metric-item__label">Posts</span>
              <span className="metric-item__value">{formatNumber(posts)}</span>
            </div>
            <div className="metric-item__bar-track">
              <div
                className="metric-item__bar-fill metric-item__bar-fill--pink"
                style={{ width: `${postsWidth}%` }}
              />
            </div>
          </div>

          {/* Ratio */}
          <div className="metric-item">
            <div className="metric-item__header">
              <span className="metric-item__label">F/F Ratio</span>
              <span className="metric-item__value">{follower_following_ratio.toFixed(2)}</span>
            </div>
            <div className="metric-item__bar-track">
              <div
                className="metric-item__bar-fill metric-item__bar-fill--green"
                style={{ width: `${ratioWidth}%` }}
              />
            </div>
          </div>

          {/* Bio */}
          <div className="metric-item metric-item--boolean">
            <span className="metric-item__label">Bio</span>
            <span
              className={`metric-item__bool-badge ${
                has_bio ? 'metric-item__bool-badge--yes' : 'metric-item__bool-badge--no'
              }`}
            >
              {has_bio ? '✓ Present' : '✗ Missing'}
            </span>
          </div>

          {/* Profile Pic */}
          <div className="metric-item metric-item--boolean">
            <span className="metric-item__label">Profile Pic</span>
            <span
              className={`metric-item__bool-badge ${
                has_profile_pic ? 'metric-item__bool-badge--yes' : 'metric-item__bool-badge--no'
              }`}
            >
              {has_profile_pic ? '✓ Present' : '✗ Missing'}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
