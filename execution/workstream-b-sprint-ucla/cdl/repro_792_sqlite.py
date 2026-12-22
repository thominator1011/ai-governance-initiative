#!/usr/bin/env python3
"""Reproduce dmptool-doc #792 with synthetic IDs that differ across versions."""

import sqlite3

OLD_SQL = """
SELECT
    vcs.id AS versionedCustomSectionId,
    vcs.customSectionId,
    vcq.id AS versionedCustomQuestionId,
    a.id AS answerId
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
"""

NEW_SQL = """
SELECT
    vcs.id AS versionedCustomSectionId,
    vcs.customSectionId,
    vcq.id AS versionedCustomQuestionId,
    a.id AS answerId
FROM versionedTemplateCustomizations vtc
  JOIN versionedCustomSections vcs
    ON vcs.versionedTemplateCustomizationId = vtc.id
  LEFT JOIN versionedCustomQuestions vcq
    ON vcq.versionedTemplateCustomizationId = vtc.id
    AND vcq.versionedSectionType = 'CUSTOM'
    AND vcq.versionedSectionId = vcs.customSectionId
  LEFT JOIN answers a
    ON a.versionedCustomSectionId = vcs.customSectionId
    AND a.versionedCustomQuestionId = vcq.id
    AND a.planId = ?
WHERE vtc.id = ?
"""


def main() -> None:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE versionedTemplateCustomizations (id INTEGER PRIMARY KEY);
        CREATE TABLE versionedCustomSections (
            id INTEGER PRIMARY KEY,
            versionedTemplateCustomizationId INTEGER,
            customSectionId INTEGER
        );
        CREATE TABLE versionedCustomQuestions (
            id INTEGER PRIMARY KEY,
            versionedTemplateCustomizationId INTEGER,
            versionedSectionType TEXT,
            versionedSectionId INTEGER
        );
        CREATE TABLE answers (
            id INTEGER PRIMARY KEY,
            planId INTEGER,
            versionedCustomSectionId INTEGER,
            versionedCustomQuestionId INTEGER
        );
        INSERT INTO versionedTemplateCustomizations (id) VALUES (7);
        -- Versioned row id 501 differs from unversioned customSections.id 12.
        INSERT INTO versionedCustomSections (id, versionedTemplateCustomizationId, customSectionId)
        VALUES (501, 7, 12);
        -- Snapshot stores the unversioned customSections.id in versionedSectionId.
        INSERT INTO versionedCustomQuestions (
            id, versionedTemplateCustomizationId, versionedSectionType, versionedSectionId
        ) VALUES (900, 7, 'CUSTOM', 12);
        -- Plan authoring stores customSectionId, not versionedCustomSections.id.
        INSERT INTO answers (id, planId, versionedCustomSectionId, versionedCustomQuestionId)
        VALUES (33, 123, 12, 900);
        """
    )

    old_rows = cur.execute(OLD_SQL, (123, 7)).fetchall()
    new_rows = cur.execute(NEW_SQL, (123, 7)).fetchall()
    print("old_join_rows", old_rows)
    print("new_join_rows", new_rows)

    old_found_question = any(row[2] is not None for row in old_rows)
    new_found_question = any(row[2] is not None for row in new_rows)
    new_found_answer = any(row[3] is not None for row in new_rows)
    print("old_found_question", old_found_question)
    print("new_found_question", new_found_question)
    print("new_found_answer", new_found_answer)

    if old_found_question:
        raise SystemExit("expected old join to miss the custom question")
    if not (new_found_question and new_found_answer):
        raise SystemExit("expected corrected join to return the question and answer")
    print("reproduction_ok")


if __name__ == "__main__":
    main()
