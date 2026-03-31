export default function Header() {
  return (
    <header className="header">
      <div className="header__icon-row">
        <div className="header__logo">🔍</div>
        <h1 className="header__title">FakeGuard</h1>
      </div>
      <p className="header__subtitle">
        AI-powered Instagram profile authenticity detector.
        <br />
        Paste a profile URL and let our ML model do the rest.
      </p>
    </header>
  );
}
