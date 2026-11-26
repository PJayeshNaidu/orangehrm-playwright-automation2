# Local knowledge database

`knowledge.sqlite` is a real, small SQLite database containing a `schema_info` table and a `review_notes` table. Its rows describe pending synthetic scaffold cases only.

The database is ignored by Git and is not compatible review history for a production validator. `tools/review/knowledge.py` can search its notes. No case has been approved or executed on the basis of these notes.

