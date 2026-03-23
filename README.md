# 📚 Cutter-Sanborn Web Generator

A modern, web-based replacement for the legacy `Cutter110.exe` desktop utility. This application provides a deterministic lookup for the **Cutter-Sanborn Three-Figure Revised** table, allowing librarians and system administrators to generate precise call number suffixes via a clean browser interface.

## ✨ Features
* **Prefix Matching:** Uses a longest-prefix-match algorithm to ensure maximum depth (3-4 digits).
* **Data-Driven:** Driven by a customizable `cutter_table.json` rather than hard-coded library logic.
* **Modern UI:** Built with Streamlit for a responsive, cross-platform experience.
* **Admin-Friendly:** Managed with `uv` for lightning-fast environment setup and reproducibility.

## 🛠️ Tech Stack
* **Language:** Python 3.12+
* **Interface:** [Streamlit](https://streamlit.io/)
* **Package Manager:** [uv](https://github.com/astral-sh/uv)

## 🚀 Installation & Local Development

This project uses `uv` for dependency management. If you don't have it installed:
```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
```

### 1. Setup Environment
Clone the repo and initialize the environment:
```bash
git clone [https://github.com/johnwinsor/cutter-generator.git](https://github.com/johnwinsor/cutter-generator.git)
cd cutter-generator
uv sync
```

### 2. Run the Application
You can run the app directly without manually activating a virtual environment:
```bash
uv run streamlit run app.py
```

## 📖 Usage
1. Enter the author's name or the title (e.g., `Winsor, John` or `MacIntosh`).
2. The app searches `cutter_table.json` for the longest matching prefix.
3. The resulting Cutter number (e.g., `W782`) is displayed in the center of the screen.

## 🔧 Data Customization
The accuracy of the tool depends on `cutter_table.json`. To add or update entries, edit the JSON file following this format:
```json
{
    "Wil": "641",
    "Wilson": "646",
    "Wins": "782"
}
```
The search algorithm is "greedy," meaning it will always prefer the most specific match (e.g., "Wilson" over "Wil").

## 🌐 Deployment
To share this tool with your library team, you have two primary options:

1. **Streamlit Community Cloud (Recommended):** - Push this repo to GitHub.
   - Connect your GitHub to [share.streamlit.io](https://share.streamlit.io).
   - It will deploy automatically and provide a public URL for free.
   
2. **Local Network:**
   - Run the app on a dedicated workstation in the library.
   - Use the "External URL" provided by Streamlit in your terminal so other computers on the same WiFi/LAN can access it.

## 📂 Project Structure
* `app.py`: The Python script containing the UI and lookup logic.
* `cutter_table.json`: The data source for all Cutter mappings.
* `pyproject.toml`: Project metadata and dependencies.
* `.gitignore`: Prevents temporary files and environments from being tracked by Git.

## ⚖️ License
Distributed under the MIT License.
```

---

### Final Setup Checklist
Before you push this to GitHub, ensure your folder contains these files:

1.  **`app.py`**: (The version using the `lookup_cutter` function and JSON loading).
2.  **`cutter_table.json`**: (Your list of name-to-number mappings).
3.  **`README.md`**: (The text above).
4.  **`.gitignore`**: (The file we created to ignore `.venv/` and `__pycache__/`).
5.  **`pyproject.toml`**: (Created automatically when you ran `uv init`).

With these files in place, you have a professional-grade repository that effectively replaces your old software and is much easier to maintain!