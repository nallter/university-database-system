"""Local smoke check using temporary data; no external model requests."""
import os, sys, secrets, tempfile, contextlib
from pathlib import Path
root = Path(__file__).resolve().parents[1]
os.environ['SECRET_KEY'] = secrets.token_hex(32)
os.environ['JWT_SECRET_KEY'] = secrets.token_hex(32)
with tempfile.TemporaryDirectory(prefix='project-smoke-') as tmp, contextlib.chdir(tmp):
    sys.path.insert(0,str(root))
    from database.db import init_db,engine
    from sqlalchemy import inspect
    init_db()
    tables=inspect(engine).get_table_names()
    assert {'student','course','enrollment','message'}.issubset(tables),tables
    import main
    assert list(main.USER_DB)==['admin']
    engine.dispose()
    print('PASS: schema creation, application import, original student login list excluded; GUI not exercised')
