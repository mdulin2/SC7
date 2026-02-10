import { useState, useEffect } from 'react';
import Link from 'next/link';
import styles from '../styles/Challenge.module.css';

export default function ErrorChallenge() {
  const [userId, setUserId] = useState('1');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [info, setInfo] = useState(null);
  const [users, setUsers] = useState([]);

  useEffect(() => {
    // Fetch challenge info
    fetch('/api/error/info')
      .then(res => res.json())
      .then(data => setInfo(data))
      .catch(err => console.error('Failed to load challenge info:', err));

    // Fetch user list
    fetch('/api/error/users')
      .then(res => res.json())
      .then(data => {
        if (data.success) {
          setUsers(data.users);
        }
      })
      .catch(err => console.error('Failed to load users:', err));
  }, []);

  async function handleCheck(e) {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch(`/api/error/check?id=${encodeURIComponent(userId)}`);
      const data = await response.json();
      setResult(data);
    } catch (error) {
      setResult({
        success: false,
        error: 'Network error: ' + error.message,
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
        <h1>Challenge 3: Error-based SQL Injection</h1>

        {info && (
          <div className={styles.infoBox}>
            <h3>{info.challenge}</h3>
            <p>{info.description}</p>
            <p className={styles.hint}><strong>Hint:</strong> {info.hint}</p>
            <p className={styles.difficulty}>Difficulty: {info.difficulty}</p>
            {info.target_info && (
              <div className={styles.targetInfo}>
                <strong>Target:</strong> Table: <code>{info.target_info.table}</code>, Column: <code>{info.target_info.column}</code>
              </div>
            )}
            {info.side_channel_explanation && (
              <div className={styles.sideChannelBox}>
                <h4>Understanding Side Channels</h4>
                <div className={styles.conceptSection}>
                  <strong>What is a side channel?</strong>
                  <p>{info.side_channel_explanation.what_is_it}</p>
                </div>
                <div className={styles.conceptSection}>
                  <strong>Why is it useful here?</strong>
                  <p>{info.side_channel_explanation.why_useful_here}</p>
                </div>
              </div>
            )}
            {info.technical_note && (
              <p className={styles.technicalNote}><em>{info.technical_note}</em></p>
            )}
          </div>
        )}

        <div className={styles.challengeBox}>
          <h2>User Lookup</h2>

          {users.length > 0 && (
            <div className={styles.productList}>
              <h3>Known Users:</h3>
              <ul>
                {users.map(user => (
                  <li key={user.id}>
                    ID: {user.id} - {user.username}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <form onSubmit={handleCheck} className={styles.form}>
            <div className={styles.formGroup}>
              <label htmlFor="userId">User ID:</label>
              <input
                type="text"
                id="userId"
                value={userId}
                onChange={(e) => setUserId(e.target.value)}
                placeholder="Enter user ID"
                required
              />
            </div>

            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Checking...' : 'Check User'}
            </button>
          </form>

          {result && (
            <div className={result.success ? styles.success : styles.error}>
              <h3>{result.success ? 'Result:' : 'Error:'}</h3>
              {result.success ? (
                <div>
                  <p><strong>User exists:</strong> {result.exists ? 'Yes' : 'No'}</p>
                  {result.username && (
                    <p><strong>Username:</strong> {result.username}</p>
                  )}
                  <p className={styles.queryTime}>
                    <strong>Query time:</strong> {result.elapsed_ms} ms
                  </p>
                </div>
              ) : (
                <>
                  <div className={styles.queryBox}>
                    <strong>SQL Error:</strong>
                    <pre className={styles.code}>{result.error}</pre>
                  </div>
                  {result.elapsed_ms && (
                    <p className={styles.queryTime}>
                      <strong>Query time:</strong> {result.elapsed_ms} ms
                    </p>
                  )}
                </>
              )}
            </div>
          )}
        </div>

        <div className={styles.tips}>
          <h3>Challenge Information:</h3>
          <ul>
            <li>This endpoint only returns whether a user exists - no direct data is shown</li>
            <li>The flag is stored in the "admin_secrets" table</li>
            <li>Use the "exists" field (true/false) to extract data character by character</li>
          </ul>
        </div>
      </main>
    </div>
  );
}
