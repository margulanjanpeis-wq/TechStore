import { useState } from 'react';
import { Link } from 'react-router-dom';
import api from '../api/axios';
import './Auth.css';

export default function ResetPassword() {
  const [token] = useState(() =>
    new URLSearchParams(window.location.hash.slice(1))
      .get('token') || ''
  );

  const [password, setPassword] = useState('');
  const [confirm, setConfirm] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    if (!token) {
      setError('Қалпына келтіру сілтемесі жарамсыз.');
      return;
    }

    if (password.length < 8 || password.length > 128) {
      setError('Құпиясөз 8-128 таңбадан тұруы керек.');
      return;
    }

    if (password !== confirm) {
      setError('Құпиясөздер сәйкес келмейді.');
      return;
    }

    setLoading(true);

    try {
      await api.post('/api/auth/reset-password', {
        token,
        new_password: password
      });

      setPassword('');
      setConfirm('');
      window.history.replaceState(
        null, '', window.location.pathname
      );
      setSuccess(true);
    } catch (err) {
      setError(
        typeof err.response?.data?.detail === 'string'
          ? err.response.data.detail
          : 'Құпиясөзді өзгерту мүмкін болмады.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-container">
        <div className="auth-logo">
          <div className="auth-logo-icon">🔐</div>
        </div>

        <h2>Жаңа құпиясөз</h2>
        <p className="auth-subtitle">
          Аккаунтыңызға жаңа құпиясөз орнатыңыз.
        </p>

        {error && <div className="auth-error">{error}</div>}

        {success ? (
          <div className="auth-success">
            Құпиясөз сәтті өзгертілді!
          </div>
        ) : !token ? (
          <div className="auth-error">
            Қалпына келтіру сілтемесі жарамсыз.
          </div>
        ) : (
          <form className="auth-form" onSubmit={handleSubmit}>
            <div className="auth-field">
              <label htmlFor="new-password">
                Жаңа құпиясөз
              </label>
              <div className="auth-input-wrap">
                <span className="auth-input-icon">🔒</span>
                <input
                  id="new-password"
                  type={showPassword ? 'text' : 'password'}
                  placeholder="Кемінде 8 таңба"
                  value={password}
                  onChange={e => setPassword(e.target.value)}
                  autoComplete="new-password"
                  minLength={8}
                  maxLength={128}
                  disabled={loading}
                  required
                />
                <button
                  type="button"
                  className="auth-password-toggle"
                  aria-label="Құпиясөзді көрсету немесе жасыру"
                  aria-pressed={showPassword}
                  onClick={() => setShowPassword(v => !v)}
                >
                  {showPassword ? '🙈' : '👁'}
                </button>
              </div>
            </div>

            <div className="auth-field">
              <label htmlFor="confirm-password">
                Құпиясөзді қайталаңыз
              </label>
              <div className="auth-input-wrap">
                <span className="auth-input-icon">🔒</span>
                <input
                  id="confirm-password"
                  type={showPassword ? 'text' : 'password'}
                  value={confirm}
                  onChange={e => setConfirm(e.target.value)}
                  autoComplete="new-password"
                  minLength={8}
                  maxLength={128}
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
              {loading ? 'Сақталуда...' : 'Құпиясөзді өзгерту'}
            </button>
          </form>
        )}

        <p className="auth-link">
          <Link to="/login">← Кіру бетіне оралу</Link>
        </p>
      </div>
    </div>
  );
}
