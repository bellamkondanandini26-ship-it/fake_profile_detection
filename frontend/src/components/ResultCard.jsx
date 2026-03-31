import { useEffect, useState } from 'react';

export default function ResultCard({ prediction, confidence, username }) {
  const isFake = prediction === 'FAKE';
  const circumference = 2 * Math.PI * 52; // radius = 52
  const [offset, setOffset] = useState(circumference);

  useEffect(() => {
    // Animate the ring fill
    const timer = setTimeout(() => {
      const progress = confidence / 100;
      setOffset(circumference * (1 - progress));
    }, 100);
    return () => clearTimeout(timer);
  }, [confidence, circumference]);

  const strokeColor = isFake
    ? 'url(#gradient-danger)'
    : 'url(#gradient-success)';

  return (
    <div className="result-card" id="result-card">
      <div className="result-card__inner glass-card">
        {/* Username pill */}
        <div className="result-card__username">
          <span>@{username}</span>
        </div>

        {/* Prediction badge */}
        <div
          className={`result-card__badge ${
            isFake ? 'result-card__badge--fake' : 'result-card__badge--real'
          }`}
        >
          <span className="result-card__badge-icon">
            {isFake ? '🚫' : '✅'}
          </span>
          {prediction}
        </div>

        {/* Confidence ring */}
        <div className="result-card__confidence">
          <div className="result-card__confidence-label">Confidence</div>
          <div className="result-card__confidence-ring">
            <svg width="120" height="120" viewBox="0 0 120 120">
              <defs>
                <linearGradient id="gradient-danger" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#ef4444" />
                  <stop offset="100%" stopColor="#ec4899" />
                </linearGradient>
                <linearGradient id="gradient-success" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#10b981" />
                  <stop offset="100%" stopColor="#06b6d4" />
                </linearGradient>
              </defs>
              <circle className="ring-bg" cx="60" cy="60" r="52" />
              <circle
                className="ring-fill"
                cx="60"
                cy="60"
                r="52"
                stroke={strokeColor}
                strokeDasharray={circumference}
                strokeDashoffset={offset}
              />
            </svg>
            <div className="result-card__confidence-value">
              <span
                className="result-card__confidence-number"
                style={{ color: isFake ? '#fca5a5' : '#6ee7b7' }}
              >
                {confidence}
              </span>
              <span className="result-card__confidence-percent">%</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
