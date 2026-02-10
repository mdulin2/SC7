import { useState, useEffect } from 'react';
import Link from 'next/link';
import styles from '../styles/Challenge.module.css';

export default function UnionChallenge() {
  const [productId, setProductId] = useState('1');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [info, setInfo] = useState(null);
  const [products, setProducts] = useState([]);

  useEffect(() => {
    // Fetch challenge info
    fetch('/api/union/info')
      .then(res => res.json())
      .then(data => setInfo(data))
      .catch(err => console.error('Failed to load challenge info:', err));

    // Fetch product list
    fetch('/api/union/list')
      .then(res => res.json())
      .then(data => {
        if (data.success) {
          setProducts(data.products);
        }
      })
      .catch(err => console.error('Failed to load products:', err));
  }, []);

  async function handleSearch(e) {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch(`/api/union/search?id=${encodeURIComponent(productId)}`);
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
        <h1>Challenge 2: UNION-based SQL Injection</h1>

        {info && (
          <div className={styles.infoBox}>
            <h3>{info.challenge}</h3>
            <p>{info.description}</p>
            <p className={styles.hint}><strong>Hint:</strong> {info.hint}</p>
            <p className={styles.difficulty}>Difficulty: {info.difficulty}</p>
          </div>
        )}

        <div className={styles.challengeBox}>
          <h2>Product Search</h2>

          {products.length > 0 && (
            <div className={styles.productList}>
              <h3>Available Products:</h3>
              <ul>
                {products.map(product => (
                  <li key={product.id}>
                    ID: {product.id} - {product.name} (${product.price})
                  </li>
                ))}
              </ul>
            </div>
          )}

          <form onSubmit={handleSearch} className={styles.form}>
            <div className={styles.formGroup}>
              <label htmlFor="productId">Product ID:</label>
              <input
                type="text"
                id="productId"
                value={productId}
                onChange={(e) => setProductId(e.target.value)}
                placeholder="Enter product ID"
                required
              />
            </div>

            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Searching...' : 'Search'}
            </button>
          </form>

          {result && (
            <div className={result.success ? styles.success : styles.error}>
              <h3>{result.success ? 'Search Results:' : 'Error:'}</h3>
              {result.success && result.products && result.products.length > 0 ? (
                <>
                  <table className={styles.table}>
                    <thead>
                      <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Description</th>
                      </tr>
                    </thead>
                    <tbody>
                      {result.products.map((product, idx) => (
                        <tr key={idx}>
                          <td>{product.id}</td>
                          <td>{product.name}</td>
                          <td>{product.description}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  {result.query && (
                    <div className={styles.queryBox}>
                      <strong>SQL Query Executed:</strong>
                      <pre className={styles.code}>{result.query}</pre>
                    </div>
                  )}
                  {result.query_template && (
                    <div className={styles.queryBox}>
                      <strong>Query Template:</strong>
                      <pre className={styles.code}>{result.query_template}</pre>
                    </div>
                  )}
                </>
              ) : result.success ? (
                <p>No products found</p>
              ) : (
                <>
                  <p className={styles.errorText}>{result.error}</p>
                  {result.query && (
                    <div className={styles.queryBox}>
                      <strong>SQL Query Executed:</strong>
                      <pre className={styles.code}>{result.query}</pre>
                    </div>
                  )}
                  {result.query_template && (
                    <div className={styles.queryBox}>
                      <strong>Query Template:</strong>
                      <pre className={styles.code}>{result.query_template}</pre>
                    </div>
                  )}
                  {result.hint && <p className={styles.hint}>{result.hint}</p>}
                </>
              )}
            </div>
          )}
        </div>

        <div className={styles.tips}>
          <h3>Challenge Information:</h3>
          <ul>
            <li>Try searching for different product IDs (1-6)</li>
            <li>The query template and any SQL errors are shown below the results</li>
            <li>Goal: Find and extract the hidden flag</li>
          </ul>
        </div>
      </main>
    </div>
  );
}
