# 🚔 Crime Record Management System

A sleek, interactive Command-Line Interface (CLI) application for managing criminal records and offences. Built with Python and PostgreSQL, this system features a beautifully styled terminal UI (powered by the `rich` library) and provides full CRUD (Create, Read, Update, Delete) functionality alongside advanced database statistics.

## ✨ Features

* **Secure Authentication:** Basic terminal login system to restrict access.
* **Modern Terminal UI:** Styled text, bordered panels, and auto-formatted data tables.
* **Full CRUD Operations:** 
  * Add new crime categories (offence types) and specific crime records.
  * Modify existing records dynamically.
  * Safely delete records with confirmation prompts.
* **Advanced Database Search:** Query the database by specific fields (Date, Offence Type, Complaint By, Address, Phone, Status).
* **View All Records:** Instantly fetch and display the entire database in a clean, readable grid.
* **Analytics Dashboard:** Automatically calculates total records, total categories, and determines the most frequent offence.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Database:** PostgreSQL
* **Libraries:** 
  * `psycopg2-binary` (PostgreSQL adapter)
  * `rich` (Advanced terminal formatting)

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/crime-record-management.git
cd crime-record-management
```

### 2. Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 3. Database Setup (PostgreSQL)
1. Ensure PostgreSQL is installed and running on your machine.
2. Open **pgAdmin** (or your preferred database manager) and create a new database named `crime`.
3. Open the `crime_postgres.sql` file provided in this repository and run the queries inside the `crime` database. This will create the required `login`, `crime_type`, and `crime_record` tables.
4. **Update Credentials:** Open `crime_record_management_system.py` and navigate to line 15:
   ```python
   conn = psycopg2.connect(host='localhost',dbname='crime',user='postgres',password='YOUR_PASSWORD_HERE')
   ```
   Replace `'YOUR_PASSWORD_HERE'` with your actual PostgreSQL password.

### 4. Run the Application
```bash
python main.py
```

*Note: The default login credentials (inserted by the SQL setup file) are Username: `admin` / Password: `admin`.*

## 📸 Screenshots
*(You can take a screenshot of your beautiful new terminal interface and put the image link here!)*

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
