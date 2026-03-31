export default function Loader() {
  return (
    <div className="loader" role="status" aria-label="Analyzing profile">
      <div className="loader__rings">
        <div className="loader__ring loader__ring--outer" />
        <div className="loader__ring loader__ring--middle" />
        <div className="loader__ring loader__ring--inner" />
      </div>
      <div className="loader__text">Analyzing profile...</div>
      <div className="loader__subtext">
        Fetching data &amp; running ML model
      </div>
    </div>
  );
}
