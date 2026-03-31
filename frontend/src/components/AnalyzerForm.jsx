import { useState } from 'react';

export default function AnalyzerForm({ onAnalyze, isLoading }) {
  const [url, setUrl] = useState('');
  const [error, setError] = useState('');

  const validateUrl = (input) => {
    const trimmed = input.trim();
    if (!trimmed) return 'Please enter an Instagram profile URL';

    const pattern = /^(https?:\/\/)?(www\.)?instagram\.com\/[A-Za-z0-9_.]+\/?$/;
    if (!pattern.test(trimmed)) {
      return 'Please enter a valid Instagram URL (e.g., https://instagram.com/username)';
    }

    return '';
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validationError = validateUrl(url);
    if (validationError) {
      setError(validationError);
      return;
    }
    setError('');
    onAnalyze(url.trim());
  };

  return (
    <div className="analyzer-form">
      <form onSubmit={handleSubmit} className="analyzer-form__card glass-card">
        <div className="analyzer-form__input-group">
          <div className="analyzer-form__input-wrapper">
            <span className="analyzer-form__icon">📷</span>
            <input
              id="instagram-url-input"
              type="text"
              className="analyzer-form__input"
              placeholder="https://www.instagram.com/username"
              value={url}
              onChange={(e) => {
                setUrl(e.target.value);
                if (error) setError('');
              }}
              disabled={isLoading}
              autoComplete="off"
              spellCheck="false"
            />
          </div>
          <button
            id="analyze-button"
            type="submit"
            className="analyzer-form__btn"
            disabled={isLoading}
          >
            {isLoading ? (
              <>
                <div className="analyzer-form__btn-spinner" />
                Analyzing...
              </>
            ) : (
              <>🚀 Analyze</>
            )}
          </button>
        </div>
        {error && (
          <div className="analyzer-form__error" role="alert">
            ⚠️ {error}
          </div>
        )}
      </form>
    </div>
  );
}
