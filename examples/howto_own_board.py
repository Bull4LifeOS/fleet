"""examples.howto_own_board - a runnable walkthrough of a board you own.

``examples.howto_board`` shows the hosted demo board over HTTP. This example is
the next step for a user who wants a board they own: it builds a local SQLite
board in a temporary folder from written settings (the config switch), exercises
the same five board calls -- ``create``, ``rows``, ``row``, ``claim`` and
``note`` -- checks the settings offline with :mod:`superleader.board_config_check`,
and moves the rows as JSON with :mod:`superleader.board_transfer` (export then
import into a second owned board). Everything runs on the standard library
against the real modules, with no network, no account and no token.

A new user runs ``python -m examples.howto_own_board`` and watches the whole
owned-board loop finish in well under ten seconds. Removing the temporary folder
leaves no trace.

When the :mod:`superleader.board_doctor` row lands, this example -- which already
opens and inspects a real SQLite file -- is the natural place to show its
read-only report.
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import board_config_check, board_factory, board_transfer, config


# A generic agent handle, as the kit itself uses; not a person or account.
AGENT = "a1"

# Three rows with varied score and cost so the board is not trivial.
SEED_ROWS = [
    ("own board: rank the queue", 8, 1),
    ("own board: write the walkthrough", 5, 2),
    ("own board: export a backup", 3, 1),
]


def _write_config(path, db_path):
    """Write a sqlite-backend settings file, as ``board init`` would.

    The file names only the backend, the agent and the database path; it holds
    no token (the sqlite backend needs none), so it is safe to write anywhere.
    """
    settings = {"backend": "sqlite", "agent": AGENT, "db_path": db_path}
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(settings, handle, indent=2)
        handle.write("\n")


def main():
    # A throwaway folder holds the two board files and the JSON export, so the
    # example never touches the repository or the user's real board.
    with tempfile.TemporaryDirectory(prefix="own-board-") as tmp:
        source_db = os.path.join(tmp, "board.db")
        target_db = os.path.join(tmp, "board-copy.db")
        export_path = os.path.join(tmp, "board-export.json")
        config_path = os.path.join(tmp, "config.json")
        _write_config(config_path, source_db)

        # --- 0. settings and the offline check ---------------------------
        print("0. settings and the offline check (board_config_check)")
        settings = config.load(path=config_path, environ={})
        print("   backend=%r agent=%r db_path=%s" % (settings.backend, settings.agent, settings.db_path))
        found = board_config_check.problems(settings, environ={})
        print("   board_config_check found %d problems" % len(found))
        for problem in found:
            print("   - %s" % problem)
        if not found:
            print("   settings look usable; building the board they name")

        # The config switch: settings become a backend, no caller changed.
        with board_factory.build(settings, environ={}) as source:
            print("   config switch built a %s" % type(source).__name__)

            # --- 1. create -----------------------------------------------
            print("1. create")
            first_id = None
            for title, score, cost in SEED_ROWS:
                created = source.create(title=title, assignee=AGENT, score=score, cost=cost)
                if first_id is None:
                    first_id = created.get("id")
                print("   created row %s: %s" % (created.get("id"), created.get("title")))

            # --- 2. rows -------------------------------------------------
            print("2. rows")
            all_rows = source.rows()
            print("   %d rows on the board" % len(all_rows))
            for row in all_rows:
                print("   - %s: %s" % (row.get("id"), row.get("title")))

            # --- 3. row --------------------------------------------------
            print("3. row")
            one = source.row(first_id)
            print("   row %s: %s (status=%s)" % (one.get("id"), one.get("title"), one.get("status")))

            # --- 4. claim ------------------------------------------------
            print("4. claim")
            source.claim(first_id)
            claimed = source.row(first_id)
            print("   claimed row %s; status now %s" % (first_id, claimed.get("status")))

            # --- 5. note -------------------------------------------------
            print("5. note")
            source.note(first_id, "walkthrough: claimed and started")
            noted = source.row(first_id)
            print("   row %s now has %d note(s)" % (first_id, len(noted.get("notes", []))))

            # --- move the rows as JSON -----------------------------------
            print("transfer: export and import (board_transfer)")
            exported_count = board_transfer.export_rows(source, export_path)
            print("   exported %d rows to %s" % (exported_count, os.path.basename(export_path)))

        # A second board you own: export is read back through the same calls,
        # so the target backend generates its own fresh ids.
        target_settings = config.Settings(backend="sqlite", agent=AGENT, db_path=target_db)
        with board_factory.build(target_settings, environ={}) as target:
            new_ids = board_transfer.import_rows(target, export_path)
            print("   imported %d rows into the owned board (%s)"
                  % (len(new_ids), type(target).__name__))
            print("   new board has %d rows" % len(target.rows()))

        return 0


if __name__ == "__main__":
    raise SystemExit(main())