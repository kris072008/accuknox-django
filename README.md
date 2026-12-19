# AccuKnox Django Trainee assignment

Each answer is written at the top of its file, with code below that proves it.

| Question | File | Command |
|---|---|---|
| 1. Are signals synchronous or asynchronous by default? | `answers/management/commands/question1.py` | `python manage.py question1` |
| 2. Do signals run in the same thread as the caller? | `answers/management/commands/question2.py` | `python manage.py question2` |
| 3. Do signals run in the same database transaction as the caller by default? | `answers/management/commands/question3.py` | `python manage.py question3` |
| Custom classes: `Rectangle` | `answers/rectangle.py` | `python answers/rectangle.py` |

## Setup

Needs Python 3.12 or newer. On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

Question 3 uses the database, so run `migrate` first.
