import { useState, useEffect } from 'react';
import Link from 'next/link';
import styles from '../styles/Challenge.module.css';

export default function BasicChallenge() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [info, setInfo] = useState(null);

  useEffect(() => {
    // Fetch challenge info
    fetch('/api/basic/info')
      .then(res => res.json())
      .then(data => setInfo(data))
      .catch(err => console.error('Failed to load challenge info:', err));
  }, []);

  async function handleLogin(e) {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch('/api/basic/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username, password }),
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      setResult({
        success: false,
        message: 'Network error: ' + error.message,
      });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className={styles.container}>
      <nav className={styles.nav}>
        <Link href="/">&larr; Back to Challenges</Link>
      </nav>

      <main className={styles.main}>
        <h1>Challenge 1: Basic SQL Injection</h1>

        {info && (
          <div className={styles.infoBox}>
            <h3>{info.challenge}</h3>
            <p>{info.description}</p>
            <p className={styles.hint}><strong>Hint:</strong> {info.hint}</p>
            <p className={styles.difficulty}>Difficulty: {info.difficulty}</p>
          </div>
        )}

        <div className={styles.challengeBox}>
          <h2>Login Form</h2>
          <form onSubmit={handleLogin} className={styles.form}>
            <div className={styles.formGroup}>
              <label htmlFor="username">Username:</label>
              <input
                type="text"
                id="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Enter username"
                required
              />
            </div>

            <div className={styles.formGroup}>
              <label htmlFor="password">Password:</label>
              <input
                type="password"
                id="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Enter password"
                required
              />
            </div>

            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Logging in...' : 'Login'}
            </button>
          </form>

          {result && (
            <div className={result.success ? styles.success : styles.error}>
              <h3>{result.success ? '✓ Success!' : '✗ Error'}</h3>
              <p>{result.message}</p>
              {result.query && (
                <div className={styles.queryBox}>
                  <strong>SQL Query Executed:</strong>
                  <pre className={styles.code}>{result.query}</pre>
                </div>
              )}
              {result.flag && (
                <div className={styles.flag}>
                  <strong>Flag:</strong> <code>{result.flag}</code>
                </div>
              )}
              {result.user && (
                <div className={styles.userInfo}>
                  <p>Logged in as: <strong>{result.user.username}</strong></p>
                  <p>Role: <strong>{result.user.role}</strong></p>
                </div>
              )}
            </div>
          )}
        </div>

        <div className={styles.tips}>
          <h3>Challenge Information:</h3>
          <ul>
            <li>Try logging in with any username and password</li>
            <li>The SQL query executed is shown below the results</li>
            <li>Goal: Bypass authentication without knowing the correct password</li>
          </ul>
        </div>
      </main>
    </div>
  );
}
