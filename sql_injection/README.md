## SQL Injection Challenge Series

A progressive series of SQL injection challenges demonstrating different attack techniques.

### Architecture

- **Frontend:** Next.js (React-based)
- **Backend:** Flask (Python)
- **Database:** SQLite (3 separate databases for isolation)
- **Proxy:** Nginx (single entry point on port 8084)

### Security Features

1. **Database Isolation:** Each challenge uses a completely separate SQLite database file:
   - `basic.db` - Challenge 1
   - `union.db` - Challenge 2
   - `error.db` - Challenge 3

2. **Read-Only Connections:** All vulnerable endpoints use READ-ONLY database connections (`?mode=ro`), preventing:
   - File writes via `ATTACH` or `INTO OUTFILE`
   - Table modifications (`DROP`, `ALTER`, `UPDATE`, `DELETE`)
   - Data corruption

3. **File Permissions:** Database files are set to read-only mode (0444) after initialization

### Running the Challenge

```bash
./docker_run.sh
```

Or manually:
```bash
docker-compose up --build
```

Access at: `http://localhost:8084`

### Challenge Structure

```
sql_injection/
├── backend/
│   ├── app.py              # Flask API with vulnerable endpoints
│   ├── database.py         # Database initialization with read-only connections
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── pages/
│   │   ├── index.js       # Landing page with challenge menu
│   │   ├── basic.js       # Challenge 1: Login bypass
│   │   ├── union.js       # Challenge 2: UNION SELECT
│   │   └── error.js       # Challenge 3: Error-based SQLi
│   ├── styles/
│   ├── package.json
│   └── Dockerfile
├── flags/
│   ├── flag1.txt
│   ├── flag2.txt
│   └── flag3.txt
├── docker-compose.yml
├── nginx.conf
├── Challenge.md
└── Solution.md
```

### Challenges

1. **Basic SQL Injection** (Easy)
   - Classic login bypass with `' OR 1=1--`
   - Demonstrates string concatenation vulnerability

2. **UNION-based SQL Injection** (Medium)
   - Extract flag from hidden `secrets` table
   - Uses UNION SELECT to combine query results

3. **Error-based SQL Injection** (Hard)
   - No direct output, only boolean (true/false) responses
   - Extract flag character by character using `SUBSTR()` and boolean conditions

### Port Usage

- **External:** 8084 (nginx proxy)
- **Internal:**
  - Frontend: 3000 (Next.js)
  - Backend: 8000 (Flask)

### Development Notes

- Flags are mounted read-only from the top-level `flags/` directory
- Each database is initialized on backend startup
- All three challenges can be accessed simultaneously
- No cross-challenge data leakage due to separate databases
