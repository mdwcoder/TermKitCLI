import pytest
import shutil
from pathlib import Path
from termkit.storage.db import init_db, get_db_connection
from termkit.core.executor import ActionExecutor
from termkit.core.undo import UndoEngine
from termkit.core.action import Action
from termkit.modules.clean.scanner import scan_directory
# Import modules to register actions
import termkit.modules.trash.actions
import termkit.modules.shelf.actions

# Globals for test paths
TEST_ROOT = Path("./test_env")
TEST_DB = TEST_ROOT / "actions.db"
TRASH_DIR = Path.home() / ".termkit" / "trash"
SHELF_DIR = Path.home() / ".termkit" / "shelf"

@pytest.fixture(scope="function")
def test_env():
    """Sets up a clean test environment for each test."""
    if TEST_ROOT.exists():
        shutil.rmtree(TEST_ROOT)
    TEST_ROOT.mkdir()
    
    # Initialize DB
    init_db(TEST_DB)
    
    yield TEST_ROOT
    
    # Cleanup
    if TEST_ROOT.exists():
        shutil.rmtree(TEST_ROOT)

def test_trash_workflow(test_env):
    f = test_env / "file.txt"
    f.touch()
    
    executor = ActionExecutor(TEST_DB)
    action = Action(
        type="trash.put", module="trash", payload={"files": [str(f.absolute())]}
    )
    executor.execute(action)
    
    assert not f.exists()
    
    # Verify in DB
    with get_db_connection(TEST_DB) as conn:
        row = conn.execute("SELECT id FROM actions WHERE type='trash.put' LIMIT 1").fetchone()
        assert row is not None
        action_id = row['id']
        
    # Verify file in trash
    trash_path = TRASH_DIR / f"{action_id}_{f.name}"
    assert trash_path.exists()
    
    # Undo
    undo_engine = UndoEngine(TEST_DB)
    undo_engine.undo_last()
    
    assert f.exists()
    assert not trash_path.exists()

def test_shelf_workflow(test_env):
    f = test_env / "shelf_file.txt"
    f.touch()
    
    executor = ActionExecutor(TEST_DB)
    action = Action(
        type="shelf.put", module="shelf", payload={"files": [str(f.absolute())]}
    )
    executor.execute(action)
    
    assert not f.exists()
    
    undo_engine = UndoEngine(TEST_DB)
    undo_engine.undo_last()
    assert f.exists()

def test_clean_scanner(test_env):
    (test_env / "junk.tmp").touch()
    (test_env / "keep.txt").touch()
    (test_env / "nested").mkdir()
    (test_env / "nested" / "deep.log").touch()
    
    junk = scan_directory(test_env)
    names = [j.name for j in junk]
    
    assert "junk.tmp" in names
    assert "deep.log" in names
    assert "keep.txt" not in names

def test_dry_run(test_env):
    f = test_env / "safe.txt"
    f.touch()
    
    executor = ActionExecutor(TEST_DB)
    action = Action(
        type="trash.put", module="trash", payload={"files": [str(f.absolute())]}
    )
    executor.execute(action, dry_run=True)
    
    assert f.exists() # Should still exist
    
    # DB should be empty of actions
    with get_db_connection(TEST_DB) as conn:
        row = conn.execute("SELECT * FROM actions").fetchone()
        assert row is None
