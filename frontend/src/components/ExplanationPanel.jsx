export default function ExplanationPanel({ reasons, prediction }) {
  const isFake = prediction === 'FAKE';

  return (
    <div className="explanation" id="explanation-section">
      <div className="explanation__inner glass-card">
        <h3 className="explanation__title">
          🧠 {isFake ? 'Why it looks fake' : 'Why it looks real'}
        </h3>
        <ul className="explanation__list">
          {reasons.map((reason, index) => (
            <li
              key={index}
              className={`explanation__item ${
                isFake ? 'explanation__item--warning' : 'explanation__item--success'
              }`}
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <span className="explanation__item-icon">
                {isFake ? '⚠️' : '✅'}
              </span>
              <span>{reason}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
