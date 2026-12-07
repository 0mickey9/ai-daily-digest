# AI Daily Digest

AI Daily Digest is a Python prototype that ranks project activity for each employee and writes a short Markdown digest. It combines activity date, team, project-role alignment, and semantic similarity to select up to three relevant activities per employee.

## How it works

1. `src/database.py` reads employee, team, activity, and project records from PostgreSQL.
2. `src/ranking.py` embeds employee descriptions and activity descriptions with the `all-MiniLM-L6-v2` Sentence Transformers model, then scores and ranks activities.
3. `src/digest.py` writes one Markdown file per employee to `output/`.
4. `src/llm.py` can send ranked activities to a local OpenAI-compatible chat-completions endpoint for summarization.

The ranking excludes an employee's own activities and activities dated after the reference date. It considers same-day recency, team membership, project-role alignment, and semantic similarity. The current ranking returns at most three activities for each employee.

## Requirements

- Python
- PostgreSQL with the tables described below
- The packages listed in `requirements.txt`
- A local chat-completions service at `http://127.0.0.1:8080` when using the LLM summarization path in `src/main.py`

Install the Python dependencies in your environment with:

```bash
python -m pip install -r requirements.txt
```

The first ranking run may download the `all-MiniLM-L6-v2` model.

## Database configuration

Create a `.env` file in the project root with PostgreSQL connection settings:

```dotenv
DB_HOST=localhost
DB_NAME=your_database
DB_USER=your_user
DB_PORT=5432
DB_PASSWORD=your_password
```

The database connection is opened when `src/database.py` is imported. The implementation expects these tables and reads their columns in the order shown:

| Table | Expected columns |
| --- | --- |
| `employees` | `id`, `name`, `role`, `team` |
| `teams` | `id`, `name` |
| `activities` | `id`, `creator_id`, `project_id`, `description`, `created_at` |
| `projects` | `id`, `name`, `description` |

Employee roles, employee descriptions, and project-to-role mappings are currently defined in the Python source. Project names in the database must match the names used by those mappings.

## Running

The current entry point is:

```bash
python src/main.py
```

Before running it, note that `src/ranking.py` loads `github_prs.json` using an absolute path from the original development machine. Update that path in the source to point to this repository's `github_prs.json` on your system. The entry point also uses a reference date hard-coded in `src/main.py`, writes digests to `output/`, and calls the local chat-completions service for a summary.

The ranking and digest functions can also be called from Python directly. `get_top_activities_for_all_employees` accepts an optional reference date and activity list; `generate_digest` writes the selected activities for one employee.

## Project layout

- `src/database.py` — PostgreSQL loading and employee/project metadata
- `src/ranking.py` — semantic embeddings and relevance scoring
- `src/digest.py` — Markdown digest writing
- `src/llm.py` — local chat-completions integration
- `src/main.py` — current end-to-end entry point
- `data/` — sample data and data-model notes
- `tests/` — ranking and LLM evaluation scripts and fixtures
- `output/` — example generated digests

## License

This project is distributed under the MIT License. See [LICENSE.md](LICENSE.md).
