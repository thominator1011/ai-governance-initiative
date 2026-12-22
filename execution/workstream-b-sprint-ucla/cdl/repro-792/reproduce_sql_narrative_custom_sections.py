#!/usr/bin/env python3
"""Local synthetic reproduction for CDLUC3/dmptool-doc#792.

Uses SQLite fixtures only. Versioned and unversioned custom-section identifiers
are deliberately different. No production DMP Tool systems or real plan data.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results.json"

# Copied from CDLUC3/dmptool-utils src/maDMP.ts at 2ef3a0d9f3.
SQL_CURRENT = """
  SELECT
    vcs.id AS versionedCustomSectionId,
    vcs.customSectionId,
    vcs.name AS customSectionName,
    vcs.pinnedVersionedSectionType AS pinSectionType,
    vcs.pinnedVersionedSectionId AS pinSectionId,
    vcq.id AS versionedCustomQuestionId,
    vcq.customQuestionId,
    vcq.questionText AS customQuestionText,
    vcq.json AS customQuestionJSON,
    vcq.pinnedVersionedQuestionType AS pinQuestionType,
    vcq.pinnedVersionedQuestionId AS pinQuestionId,
    a.id AS answerId,
    a.json AS answerJSON
  FROM versionedTemplateCustomizations vtc
    JOIN versionedCustomSections vcs
      ON vcs.versionedTemplateCustomizationId = vtc.id
      LEFT JOIN versionedCustomQuestions vcq
        ON vcq.versionedTemplateCustomizationId = vtc.id
        AND vcq.versionedSectionType = 'CUSTOM'
        AND vcq.versionedSectionId = vcs.id
        LEFT JOIN answers a
          ON a.versionedCustomSectionId = vcs.id
          AND a.versionedCustomQuestionId = vcq.id
          AND a.planId = ?
  WHERE vtc.id = ?
  ORDER BY vcs.pinnedVersionedSectionType, vcs.pinnedVersionedSectionId,
           vcq.pinnedVersionedQuestionType, vcq.pinnedVersionedQuestionId;
"""

SQL_AUTHOR_BOTH_JOINS = SQL_CURRENT.replace(
    "AND vcq.versionedSectionId = vcs.id",
    "AND vcq.versionedSectionId = vcs.customSectionId",
).replace(
    "ON a.versionedCustomSectionId = vcs.id",
    "ON a.versionedCustomSectionId = vcs.customSectionId",
)

SQL_VCQ_ONLY = SQL_CURRENT.replace(
    "AND vcq.versionedSectionId = vcs.id",
    "AND vcq.versionedSectionId = vcs.customSectionId",
)

PLAN_ID = 136799
VTC_ID = 7
CUSTOM_SECTION_ID = 10  # customSections.id / unversioned
VERSIONED_CUSTOM_SECTION_ID = 90  # versionedCustomSections.id
VERSIONED_CUSTOM_QUESTION_ID = 300
CUSTOM_QUESTION_ID = 30


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(
        """
        CREATE TABLE versionedTemplateCustomizations (
          id INTEGER PRIMARY KEY
        );
        CREATE TABLE customSections (
          id INTEGER PRIMARY KEY,
          name TEXT
        );
        CREATE TABLE versionedCustomSections (
          id INTEGER PRIMARY KEY,
          versionedTemplateCustomizationId INTEGER NOT NULL,
          customSectionId INTEGER NOT NULL,
          pinnedVersionedSectionType TEXT,
          pinnedVersionedSectionId INTEGER,
          name TEXT NOT NULL,
          FOREIGN KEY (customSectionId) REFERENCES customSections(id)
        );
        CREATE TABLE customQuestions (
          id INTEGER PRIMARY KEY,
          sectionType TEXT NOT NULL,
          sectionId INTEGER NOT NULL
        );
        CREATE TABLE versionedCustomQuestions (
          id INTEGER PRIMARY KEY,
          versionedTemplateCustomizationId INTEGER NOT NULL,
          customQuestionId INTEGER NOT NULL,
          versionedSectionType TEXT NOT NULL,
          versionedSectionId INTEGER NOT NULL,
          pinnedVersionedQuestionType TEXT,
          pinnedVersionedQuestionId INTEGER,
          questionText TEXT,
          json TEXT
        );
        CREATE TABLE answers (
          id INTEGER PRIMARY KEY,
          planId INTEGER NOT NULL,
          versionedCustomSectionId INTEGER,
          versionedCustomQuestionId INTEGER,
          json TEXT,
          FOREIGN KEY (versionedCustomSectionId) REFERENCES versionedCustomSections(id),
          FOREIGN KEY (versionedCustomQuestionId) REFERENCES versionedCustomQuestions(id)
        );
        """
    )
    return conn


def seed_structure(conn: sqlite3.Connection) -> None:
    conn.execute("INSERT INTO versionedTemplateCustomizations (id) VALUES (?)", (VTC_ID,))
    conn.execute(
        "INSERT INTO customSections (id, name) VALUES (?, ?)",
        (CUSTOM_SECTION_ID, "Synthetic Custom Section"),
    )
    conn.execute(
        """
        INSERT INTO versionedCustomSections (
          id, versionedTemplateCustomizationId, customSectionId,
          pinnedVersionedSectionType, pinnedVersionedSectionId, name
        ) VALUES (?, ?, ?, 'BASE', 1, 'Synthetic Custom Section')
        """,
        (VERSIONED_CUSTOM_SECTION_ID, VTC_ID, CUSTOM_SECTION_ID),
    )
    conn.execute(
        "INSERT INTO customQuestions (id, sectionType, sectionId) VALUES (?, 'CUSTOM', ?)",
        (CUSTOM_QUESTION_ID, CUSTOM_SECTION_ID),
    )
    # Mirrors snapshotCustomizationChildren: versionedSectionId = question.sectionId
    conn.execute(
        """
        INSERT INTO versionedCustomQuestions (
          id, versionedTemplateCustomizationId, customQuestionId,
          versionedSectionType, versionedSectionId, questionText, json
        ) VALUES (?, ?, ?, 'CUSTOM', ?, 'Synthetic custom question', '{"type":"textArea"}')
        """,
        (
            VERSIONED_CUSTOM_QUESTION_ID,
            VTC_ID,
            CUSTOM_QUESTION_ID,
            CUSTOM_SECTION_ID,
        ),
    )
    conn.commit()


def try_insert_answer(conn: sqlite3.Connection, section_id: int) -> dict:
    try:
        conn.execute(
            """
            INSERT INTO answers (
              id, planId, versionedCustomSectionId, versionedCustomQuestionId, json
            ) VALUES (1, ?, ?, ?, '{"type":"textArea","answer":"synthetic"}')
            """,
            (PLAN_ID, section_id, VERSIONED_CUSTOM_QUESTION_ID),
        )
        conn.commit()
        return {"inserted": True, "section_id": section_id, "error": None}
    except sqlite3.IntegrityError as exc:
        conn.rollback()
        return {"inserted": False, "section_id": section_id, "error": str(exc)}


def run_query(conn: sqlite3.Connection, sql: str) -> list[dict]:
    rows = conn.execute(sql, (PLAN_ID, VTC_ID)).fetchall()
    return [dict(row) for row in rows]


def summarize(rows: list[dict]) -> dict:
    return {
        "row_count": len(rows),
        "question_ids": [r["versionedCustomQuestionId"] for r in rows],
        "answer_ids": [r["answerId"] for r in rows],
        "questions_present": any(r["versionedCustomQuestionId"] is not None for r in rows),
        "answers_present": any(r["answerId"] is not None for r in rows),
        "section_present": any(r["versionedCustomSectionId"] is not None for r in rows),
    }


def scenario(answer_section_id: int | None, enforce_fk: bool) -> dict:
    conn = connect()
    if not enforce_fk:
        conn.execute("PRAGMA foreign_keys = OFF")
    seed_structure(conn)
    insert_result = None
    if answer_section_id is not None:
        insert_result = try_insert_answer(conn, answer_section_id)
        if not insert_result["inserted"] and not enforce_fk:
            raise RuntimeError("insert failed with foreign keys disabled")
    current = summarize(run_query(conn, SQL_CURRENT))
    author = summarize(run_query(conn, SQL_AUTHOR_BOTH_JOINS))
    vcq_only = summarize(run_query(conn, SQL_VCQ_ONLY))
    stored = None
    if insert_result and insert_result["inserted"]:
        stored = dict(
            conn.execute(
                "SELECT id, versionedCustomSectionId, versionedCustomQuestionId FROM answers"
            ).fetchone()
        )
    conn.close()
    return {
        "enforce_fk": enforce_fk,
        "answer_section_id_attempted": answer_section_id,
        "insert": insert_result,
        "stored_answer": stored,
        "current_sql": current,
        "author_both_joins_sql": author,
        "vcq_only_sql": vcq_only,
    }


def ids_coincide_control() -> dict:
    """Fresh-local-db case described in the issue: the two ids happen to match."""
    conn = connect()
    conn.execute("INSERT INTO versionedTemplateCustomizations (id) VALUES (?)", (VTC_ID,))
    conn.execute(
        "INSERT INTO customSections (id, name) VALUES (?, ?)",
        (10, "Coincident ids"),
    )
    conn.execute(
        """
        INSERT INTO versionedCustomSections (
          id, versionedTemplateCustomizationId, customSectionId,
          pinnedVersionedSectionType, pinnedVersionedSectionId, name
        ) VALUES (10, ?, 10, 'BASE', 1, 'Coincident ids')
        """,
        (VTC_ID,),
    )
    conn.execute(
        """
        INSERT INTO versionedCustomQuestions (
          id, versionedTemplateCustomizationId, customQuestionId,
          versionedSectionType, versionedSectionId, questionText, json
        ) VALUES (300, ?, 30, 'CUSTOM', 10, 'Q', '{}')
        """,
        (VTC_ID,),
    )
    conn.execute(
        """
        INSERT INTO answers (
          id, planId, versionedCustomSectionId, versionedCustomQuestionId, json
        ) VALUES (1, ?, 10, 300, '{"answer":"x"}')
        """,
        (PLAN_ID,),
    )
    conn.commit()
    result = {
        "current_sql": summarize(run_query(conn, SQL_CURRENT)),
        "author_both_joins_sql": summarize(run_query(conn, SQL_AUTHOR_BOTH_JOINS)),
        "vcq_only_sql": summarize(run_query(conn, SQL_VCQ_ONLY)),
    }
    conn.close()
    return result


def main() -> None:
    results = {
        "identifiers": {
            "customSections.id": CUSTOM_SECTION_ID,
            "versionedCustomSections.id": VERSIONED_CUSTOM_SECTION_ID,
            "versionedCustomSections.customSectionId": CUSTOM_SECTION_ID,
            "versionedCustomQuestions.versionedSectionId": CUSTOM_SECTION_ID,
            "note": "versioned and unversioned identifiers differ by construction",
        },
        "fk_on_insert_unversioned_id": scenario(CUSTOM_SECTION_ID, True),
        "fk_on_insert_versioned_id": scenario(VERSIONED_CUSTOM_SECTION_ID, True),
        "fk_off_answer_stores_unversioned_id": scenario(CUSTOM_SECTION_ID, False),
        "fk_off_answer_stores_versioned_id": scenario(VERSIONED_CUSTOM_SECTION_ID, False),
        "no_answer_row": scenario(None, True),
        "ids_coincide_control": ids_coincide_control(),
    }
    OUT.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
