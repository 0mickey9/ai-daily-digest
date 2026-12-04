# AI Daily Digest

AI Daily Digest is a system that analyzes employee activities and generates personalized daily updates for each team member. The primary goal is to reduce information overload during daily meetings by highlighting only the most relevant activities for each person.

## Features

- **Personalized Ranking**: Uses a combination of semantic similarity and heuristic rules to identify relevant activities.
- **Semantic Analysis**: Leverages `sentence-transformers` (`all-MiniLM-L6-v2`) to match activity descriptions with employee roles and responsibilities.
- **Heuristic Scoring**:
    - **Recency**: Boosts activities created on the reference day.
    - **Team Alignment**: Higher relevance for activities within the same team.
    - **Project Relevance**: Considers the employee's role in a specific project.
- **Markdown Digest Generation**: Automatically generates individual `.md` files for each employee in the `output/` directory.

## Project Structure

- `src/`: Core logic of the application.
    - `main.py`: Entry point to run the digest generation.
    - `ranking.py`: Logic for scoring and ranking activities.
    - `digest.py`: Logic for generating Markdown reports.
    - `database.py`: Database connection and data retrieval from PostgreSQL.
- `data/`: Documentation and examples of the data structure.
- `output/`: Generated digests for each employee.
- `tests/`: Evaluation scripts and test data for ranking accuracy.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- PostgreSQL database

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/ai-daily-digest.git
   cd ai-daily-digest
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   Create a `.env` file in the root directory and add your database credentials:
   ```env
   DB_HOST=your_host
   DB_NAME=your_db_name
   DB_USER=your_user
   DB_PORT=your_port
   DB_PASSWORD=your_password
   ```

### Usage

To generate the daily digests, run:

```bash
python src/main.py
```

The generated files will be saved in the `output/` directory as `[employee_name]_digest.md`.

## Data Model

The system operates on the following entities:
- **Employee**: ID, Name, Role, Team.
- **Activity**: ID, Creator, Project, Description, Timestamp.
- **Project**: ID, Name, Description.
- **Team**: ID, Name.

## License

This project is licensed under the MIT License - see the LICENSE file for details.



