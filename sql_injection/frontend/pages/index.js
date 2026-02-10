import Link from 'next/link';
import styles from '../styles/Home.module.css';

export default function Home() {
  return (
    <div className={styles.container}>
      <main className={styles.main}>
        <h1 className={styles.title}>SQL Injection Challenge Series</h1>

        <p className={styles.description}>
          Learn about SQL injection vulnerabilities through hands-on challenges
        </p>

        <div className={styles.grid}>
          <Link href="/basic" className={styles.card}>
            <h2>Challenge 1: Basic &rarr;</h2>
            <p>Login bypass with classic SQL injection</p>
            <span className={styles.difficulty}>Difficulty: Easy</span>
          </Link>

          <Link href="/union" className={styles.card}>
            <h2>Challenge 2: UNION &rarr;</h2>
            <p>Extract hidden data using UNION SELECT</p>
            <span className={styles.difficulty}>Difficulty: Medium</span>
          </Link>

          <Link href="/error" className={styles.card}>
            <h2>Challenge 3: Error-based &rarr;</h2>
            <p>Boolean-based blind SQL injection</p>
            <span className={styles.difficulty}>Difficulty: Hard</span>
          </Link>
        </div>
      </main>

      <footer className={styles.footer}>
        <p>Spokane Cyber Cup - SQL Injection Series</p>
      </footer>
    </div>
  );
}
