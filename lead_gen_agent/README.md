# 🚀 AI Lead Generation Agent

Unique AI agent that searches for leads in any niche, scrapes their website descriptions, and qualifies them using GPT-4o.

## ✨ Features
- **Niche-based searching**: Provide a niche, and it finds relevant businesses.
- **Automated Scraping**: Uses Playwright to find URLs and extract business information.
- **AI Qualification**: Uses GPT-4o to score leads from 0-10 based on relevance.
- **CSV Export**: Automatically saves results for further use.

## 🛠 Installation

1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install -r lead_gen_agent/requirements.txt
   playwright install chromium
   ```
3. Create a `.env` file in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

## 🚀 Usage

Run the agent from the root directory:
```bash
python3 -m lead_gen_agent.main "Web design agencies in London"
```

Or just run it and follow the prompt:
```bash
python3 -m lead_gen_agent.main
```

## 📅 Daily Automation (Scheduling)

To run this agent daily for a specific niche, you can use a `cron` job on Linux/macOS.

1. Open your crontab:
   ```bash
   crontab -e
   ```
2. Add a line to run the agent every morning at 9 AM:
   ```cron
   0 9 * * * cd /path/to/repo && /usr/bin/python3 -m lead_gen_agent.main "Your Daily Niche" >> lead_gen.log 2>&1
   ```

## 📁 Project Structure
- `main.py`: Entry point and orchestration.
- `scraper.py`: Handles web searching and scraping.
- `llm_handler.py`: Interface with OpenAI for lead scoring.
- `config.py`: Environment variable management.
