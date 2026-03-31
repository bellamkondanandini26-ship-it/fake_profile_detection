import { useState } from 'react';
import axios from 'axios';
import './App.css';

import Header from './components/Header';
import AnalyzerForm from './components/AnalyzerForm';
import Loader from './components/Loader';
import ResultCard from './components/ResultCard';
import MetricsChart from './components/MetricsChart';
import ExplanationPanel from './components/ExplanationPanel';

const API_URL = import.meta.env.VITE_API_URL || '';

function App() {
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleAnalyze = async (url) => {
    setIsLoading(true);
    setResult(null);
    setError('');

    try {
      const response = await axios.post(
        `${API_URL}/api/analyze`,
        { url },
        {
          headers: { 'Content-Type': 'application/json' },
          timeout: 90000, // 90s timeout for Instagram scraping
        }
      );

      setResult(response.data);
    } catch (err) {
      let message = 'Something went wrong. Please try again.';

      if (err.response) {
        // Server responded with error
        const data = err.response.data;
        message = data.message || data.error || `Server error (${err.response.status})`;
      } else if (err.code === 'ECONNABORTED') {
        message = 'Request timed out. The server might be starting up — please try again in a moment.';
      } else if (err.request) {
        message = 'Could not reach the server. Please check your connection.';
      }

      setError(message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app">
      <Header />

      <AnalyzerForm onAnalyze={handleAnalyze} isLoading={isLoading} />

      {isLoading && <Loader />}

      {error && !isLoading && (
        <div className="analyzer-form__error" role="alert" style={{ marginBottom: 24 }}>
          ⚠️ {error}
        </div>
      )}

      {result && !isLoading && (
        <>
          <ResultCard
            prediction={result.prediction}
            confidence={result.confidence}
            username={result.username}
          />
          <MetricsChart metrics={result.metrics} />
          <ExplanationPanel
            reasons={result.reasons}
            prediction={result.prediction}
          />
        </>
      )}

      <footer className="footer">
        <p>FakeGuard — AI-powered profile analysis • Built with ❤️</p>
      </footer>
    </div>
  );
}

export default App;
