# TechCrew 🤖

An AI-powered marketing toolkit built with Flask. Generate marketing campaigns, craft sales pitches, and score leads — all in one simple web interface, powered by the GROQ AI API.

---

## Features

- **📣 Marketing Campaign Generator** — Input your product, target audience, and platform to get AI-generated campaign objectives, content ideas, and ad copies.
- **💼 Sales Pitch Creator** — Describe your product and customer persona to receive a tailored pitch with value propositions, differentiators, and a call to action.
- **📈 Lead Scorer** — Enter lead details (budget, need, urgency) and get an instant lead score (0–100), conversion probability, and reasoning.
- **🗂️ History Tracking** — All results are automatically saved to a local SQLite database for future reference.

---

## Tech Stack

| Layer      | Technology        |
|------------|-------------------|
| Backend    | Python + Flask    |
| Frontend   | HTML Templates    |
| Database   | SQLite            |
| AI Service | GROQ API          |

---

## Getting Started

### Prerequisites

- Python 3.8+
- A [GROQ API key](https://console.groq.com/)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/lohithalapati/TechCrew.git
   cd TechCrew
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   Create a `.env` file in the root directory:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the app**

   ```bash
   python app.py
   ```

5. **Open in your browser**

   ```
   http://localhost:5000
   ```

---

## Project Structure

```
TechCrew/
├── app.py              # Main Flask application
├── database.db         # SQLite database (auto-created)
├── templates/          # HTML UI templates
│   ├── index.html
│   ├── campaign.html
│   ├── pitch.html
│   └── lead.html
├── .env                # Environment variables (not committed)
├── requirements.txt    # Python dependencies
└── README.md
```

---

## API Routes

| Route       | Method | Description                        |
|-------------|--------|------------------------------------|
| `/`         | GET    | Home page                          |
| `/campaign` | POST   | Generate a marketing campaign      |
| `/pitch`    | POST   | Generate a sales pitch             |
| `/lead`     | POST   | Score a lead and estimate conversion |

---

## How It Works

TechCrew sends structured prompts to the GROQ chat completions API based on user form inputs. The AI response is parsed and displayed in the UI, then saved to a local `history` table in `database.db` for later review.

```
User Input → Flask Route → GROQ API → Parsed Response → UI + Database
```

---

## Environment Variables

| Variable       | Description                        |
|----------------|------------------------------------|
| `GROQ_API_KEY` | Your GROQ API key (required)       |

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

## License

This project is open source. Feel free to fork, modify, and build on it.

---

## Author

**Lohith Alapati** — [GitHub](https://github.com/lohithalapati)
