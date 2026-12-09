import { useState } from 'react';
import { Link } from 'react-router-dom';
import api from '../api/axios';
import './Auth.css';

export default function ForgotPassword() {
  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setMessage('');

    try {
      const res = await api.post('/api/auth/forgot-password', {
        email: email.trim()
      });
      setMessage(res.data.message);
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === 'string'
          ? err.response.data.detail
          : 'Сұранысты орындау мүмкін болмады.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-container">
        <div className="auth-logo">
          <div className="auth-logo-icon">🔑</div>
        </div>

        <h2>Құпиясөзді ұмыттыңыз ба?</h2>
        <p className="auth-subtitle">
          Тіркелген email мекенжайыңызды енгізіңіз.
        </p>

        {error && <div className="auth-error">{error}</div>}
        {message && <div className="auth-success">{message}</div>}

        <form className="auth-form" onSubmit={handleSubmit}>
          <div className="auth-field">
            <label htmlFor="recovery-email">Email</label>
            <div className="auth-input-wrap">
              <span className="auth-input-icon">📧</span>
              <input
                id="recovery-email"
                type="email"
                placeholder="email@example.com"
                value={email}
                onChange={e => setEmail(e.target.value)}
                autoComplete="email"
                maxLength={100}
                disabled={loading}
                required
              />
            </div>
          </div>

          <button
            type="submit"
            className="auth-submit"
            disabled={loading}
          >
            {loading ? 'Жіберілуде...' : 'Сілтемені жіберу'}
          </button>
        </form>

        <p className="auth-link">
          <Link to="/login">← Кіру бетіне оралу</Link>
        </p>
      </div>
    </div>
  );
}
