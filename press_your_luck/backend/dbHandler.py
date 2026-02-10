import sqlite3
import uuid
import time
import logging
from functools import wraps

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Database configuration
DB_NAME = "game.db"
DB_TIMEOUT = 10.0  # 10 seconds timeout for database locks
MAX_RETRIES = 5
INITIAL_RETRY_DELAY = 0.1  # 100ms initial delay


def get_db_connection():
    """Get a database connection with WAL mode enabled and proper timeout."""
    try:
        con = sqlite3.connect(DB_NAME, timeout=DB_TIMEOUT)
        # Enable WAL mode for better concurrency
        con.execute("PRAGMA journal_mode=WAL;")
        # Set busy timeout
        con.execute(f"PRAGMA busy_timeout={int(DB_TIMEOUT * 1000)};")
        return con
    except sqlite3.Error as e:
        logger.error(f"Database connection failed: {e}")
        raise


def retry_on_db_lock(func):
    """Decorator to retry database operations on lock errors with exponential backoff."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        delay = INITIAL_RETRY_DELAY
        last_exception = None

        for attempt in range(MAX_RETRIES):
            try:
                return func(*args, **kwargs)
            except sqlite3.OperationalError as e:
                last_exception = e
                error_msg = str(e).lower()

                # Only retry on lock/busy errors
                if 'locked' in error_msg or 'busy' in error_msg:
                    if attempt < MAX_RETRIES - 1:
                        logger.warning(
                            f"Database locked on {func.__name__}, attempt {attempt + 1}/{MAX_RETRIES}. "
                            f"Retrying in {delay:.2f}s..."
                        )
                        time.sleep(delay)
                        delay *= 2  # Exponential backoff
                        continue
                    else:
                        logger.error(f"Database operation {func.__name__} failed after {MAX_RETRIES} attempts")
                else:
                    # Non-lock error, don't retry
                    logger.error(f"Database error in {func.__name__}: {e}")
                    raise
            except Exception as e:
                logger.error(f"Unexpected error in {func.__name__}: {e}")
                raise

        # If we exhausted all retries, raise the last exception
        raise last_exception

    return wrapper


def create_table():
    """Create the game table with proper schema."""
    try:
        con = get_db_connection()
        cur = con.cursor()
        cur.execute(
            "DROP TABLE IF EXISTS inProgressGame; "
        )

        cur.execute(
            """
            CREATE TABLE inProgressGame(
                id VARCHAR(36), -- UUID of the game
                board INT, -- current location on the board
                index_val INT, -- current index in the list
                state INT, -- The state of the game. Either paused, incoming or stopped
                points INT, -- The amount of points the player currently has
                PRIMARY KEY (id)
            );
            """
        )
        con.commit()
        con.close()
        logger.info("Database table created successfully")
    except Exception as e:
        logger.error(f"Failed to create table: {e}")
        raise

@retry_on_db_lock
def get_game(game_id):
    """Get game state by game ID."""
    try:
        con = get_db_connection()
        cur = con.cursor()
        cur.execute(
            """
            SELECT * FROM inProgressGame WHERE id = ?
            """, [game_id]
        )
        rows = cur.fetchall()
        con.close()

        if len(rows) == 0:
            logger.warning(f"Game not found: {game_id}")
            return False

        return rows[0]
    except Exception as e:
        logger.error(f"Failed to get game {game_id}: {e}")
        raise

@retry_on_db_lock
def set_money(game_id, amount):
    """Update the money/points for a game."""
    try:
        con = get_db_connection()
        cur = con.cursor()
        cur.execute(
            """
            UPDATE inProgressGame SET points = ? WHERE id = ?
            """, [amount, game_id]
        )
        con.commit()
        con.close()
        logger.debug(f"Set money for game {game_id}: {amount}")
    except Exception as e:
        logger.error(f"Failed to set money for game {game_id}: {e}")
        raise

@retry_on_db_lock
def set_game_board(game_id, board, index):
    """Update both board and index values atomically in a single transaction."""
    try:
        con = get_db_connection()
        cur = con.cursor()

        # Combine both updates into a single query for atomicity
        cur.execute(
            """
            UPDATE inProgressGame
            SET board = ?, index_val = ?
            WHERE id = ?
            """, [board, index, game_id]
        )

        con.commit()
        con.close()
        logger.debug(f"Set board for game {game_id}: board={board}, index={index}")
    except Exception as e:
        logger.error(f"Failed to set game board for {game_id}: {e}")
        raise

@retry_on_db_lock
def update_state(game_id, state):
    """Update the game state."""
    try:
        con = get_db_connection()
        cur = con.cursor()
        cur.execute(
            """
            UPDATE inProgressGame SET state = ? WHERE id = ?
            """, [state, game_id]
        )
        con.commit()
        con.close()
        logger.debug(f"Updated state for game {game_id}: {state}")
    except Exception as e:
        logger.error(f"Failed to update state for game {game_id}: {e}")
        raise

@retry_on_db_lock
def add_game():
    """Create a new game session and return the game ID."""
    try:
        con = get_db_connection()
        cur = con.cursor()
        caller_id = str(uuid.uuid4())
        cur.execute(
            """
            INSERT INTO inProgressGame(id, board, state, index_val, points)
            VALUES(?, ?, ?, ?, ?)
            """, [caller_id, 0, 0, 0, 0]
        )
        con.commit()
        con.close()
        logger.info(f"Created new game: {caller_id}")
        return caller_id
    except Exception as e:
        logger.error(f"Failed to create new game: {e}")
        raise

def initializeInformation():
    create_table()

if __name__ == "__main__":
    create_table()


