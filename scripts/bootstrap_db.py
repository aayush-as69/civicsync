"""Create the CivicSync schema and demo data on an empty database, then exit.

Safe to run on every container start: it does nothing once the schema exists.
Used for hosted databases (e.g. TiDB Cloud) that the deploy host can reach but
that are awkward to load by hand. Set BOOTSTRAP_SCHEMA_FILE to pick the SQL file
(default: schema_tidb.sql) and BOOTSTRAP_SEED=false to skip demo data.
"""

import os
import re
import subprocess
import sys

from dotenv import load_dotenv

load_dotenv()
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pymysql  # noqa: E402

from civicsync.config import get_db_config  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def split_statements(sql):
    sql = re.sub(r"^\s*--.*$", "", sql, flags=re.M)
    return [s.strip() for s in sql.split(";") if s.strip()]


def main():
    cfg = get_db_config()
    db_name = cfg.pop("database")
    conn = pymysql.connect(**cfg)
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT COUNT(*) FROM information_schema.TABLES "
                "WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'work_orders'",
                (db_name,),
            )
            if cur.fetchone()[0]:
                print("bootstrap: schema already present, nothing to do")
                return

            schema_file = os.path.join(ROOT, os.environ.get("BOOTSTRAP_SCHEMA_FILE", "schema_tidb.sql"))
            print(f"bootstrap: applying {os.path.basename(schema_file)}")
            with open(schema_file, encoding="utf-8") as f:
                for stmt in split_statements(f.read()):
                    cur.execute(stmt)
    finally:
        conn.close()

    if os.environ.get("BOOTSTRAP_SEED", "true").lower() in ("1", "true", "yes"):
        print("bootstrap: seeding demo data")
        subprocess.run([sys.executable, os.path.join(ROOT, "seed_data.py")], check=True, cwd=ROOT)
    print("bootstrap: done")


if __name__ == "__main__":
    main()
