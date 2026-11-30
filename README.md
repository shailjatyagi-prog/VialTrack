# VialTrack

### Laboratory Sample Organization and Retrieval System

## The Problem
During my visit to the Cytokinetics laboratory in California, I learned how difficult it can be to organize and locate large quantities of laboratory samples. With my interest in technology and biology I developed VialTrack, a centralized digital system that makes laboratory sample organization, tracking, and retrieval faster and more efficient.

## Project Goal

VialTrack is a web-based laboratory inventory management system that allows researchers to register samples, organize them within a hierarchical storage structure, and quickly retrieve their exact locations. It also supports inventory management through sample editing, deletion, and restoration from an archive.


## MVP Scope
- **Sample Registration:** Register samples with unique IDs, sample types, and descriptions.
- **Storage Organization:** Assign samples to specific locations using a hierarchy of incubators, shelves, racks, boxes, and positions.
- **Sample Search and Retrieval:** Search for samples using their unique IDs and retrieve their recorded storage locations.
- **Inventory Management:** Edit, update, and remove existing sample records.
- **Inventory Display:** View registered samples in an organized list or table.

## Tech Stack

**Programming Languages:**
- Python
- HTML
- CSS

**Libraries and Tools:**
- Flask
- Git
- GitHub
- Visual Studio Code

**Data Storage:**
- Plain text file (.txt) for active and archived sample records.

**External Data Sources:**
- No external APIs required.
- Synthetic sample data will be used for testing.

### Setup
Follow these steps to clone the repository, install the required dependencies, and run VialTrack locally.

### Prerequisites

Before getting started, make sure you have the following installed:
- Python 3 – Required to run the Flask application.
- Git – Used to clone the project repository.

Verify Python and Git are installed by running:

```bash
python3 --version
git --version
```

### 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/shailjatyagi-prog/VialTrack.git
cd VialTrack
```

This downloads the VialTrack repository from GitHub and navigates into the project directory.

### 2. Create and Activate a Virtual Environment

Create an isolated Python environment for VialTrack.

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

A virtual environment keeps the project's dependencies separate from other Python projects on your computer.

### 3. Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

This installs Flask and all other Python packages required to run VialTrack.

### 4. Initialize the Data Files

Create the data directory and the text files used to store sample records.

**macOS / Linux:**

```bash
mkdir -p data
touch data/samples.text data/deleted_samples.text
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force data
New-Item -ItemType File -Force data/samples.text
New-Item -ItemType File -Force data/deleted_samples.text
```

These files store registered laboratory samples and archived samples, respectively. A fresh installation starts with an empty inventory.

### 5. Run the Application

Start the Flask development server:

```bash
python app.py
```

Once the server starts, open the following address in your web browser to access VialTrack.

**http://127.0.0.1:5001**

The VialTrack dashboard should now appear, allowing you to register, search, view, edit, delete, and restore laboratory samples!

To stop the application, return to the terminal and press `Control + C` (macOS/Linux) or `Ctrl + C` (Windows).

### Usage
## How It Works
VialTrack uses a Flask backend connected to an HTML and CSS web interface. User requests are processed through the backend, which manages sample registration, search and retrieval, inventory management, and storage locations.

Sample records are stored in plain text files, allowing the application to save, retrieve, and update inventory information.

### System Architecture
![VialTrack System Diagram](System%20Diagram.png)

After starting VialTrack, navigate to `http://127.0.0.1:5001` and select **Register Sample** from the dashboard.

For example, enter the following sample information into the registration form:

**Example Input:**

| Field | Example Value |
|---|---|
| Sample Type | Blood |
| Description | Control sample for laboratory testing |
| Incubator | INC-01 |
| Shelf | Shelf-A |
| Rack | Rack-02 |
| Box | Box-03 |
| Position | A1 |

After submitting the form, VialTrack generates a unique 8-character Sample ID and displays a registration confirmation.

**Example Output:**

```text
Sample successfully registered!

Sample ID: A8E5A90F
Sample Type: Blood
Description: Control sample for laboratory testing
Storage Location: INC-01 / Shelf-A / Rack-02 / Box-03 / A1
```

*Note: The Sample ID shown above is an illustrative example. VialTrack generates a new unique ID for each registered sample.*

The newly registered sample will also appear in the inventory dashboard, where it can be searched, edited, or deleted.

**Verify the Installation**
After launching VialTrack, test the following features:

- [ ] Open the dashboard.
- [ ] Register a new sample and confirm that a unique Sample ID is generated.
- [ ] Search for the sample using its Sample ID.
- [ ] View the registered sample in the inventory.
- [ ] Edit the sample's information and storage location.
- [ ] Delete a sample and confirm that it appears in the archive.
- [ ] Restore the deleted sample and confirm that it returns to the inventory.

### Managing Samples
From the inventory page, users can:
- View all registered samples and their storage locations.
- Edit sample types, descriptions, and storage locations.
- Delete samples from the active inventory.
- Open the deleted-samples archive.
- Restore archived samples to the active inventory.

## Roadmap
### Completed
- [x] Set Up Project and Development Environment
- [x] Create the Sample Registration Form
- [x] Implement Sample Data Storage
- [x] Build the Storage Location System
- [x] Implement Sample Search and Retrieval
- [x] Add Inventory Management
- [x] Create an Organized Inventory Display
- [x] Test, Debug, and Finalize the Application

### Planned — VialTrack 2.0+
- [ ] Sample movement history and tracking
- [ ] Advanced filtering by sample type, date, and location
- [ ] Inventory analytics and storage capacity statistics
- [ ] Bulk CSV sample imports
- [ ] Image-based vial identification and search
- [ ] Visual storage map showing occupied and available positions

## Project Documentation
- Eisenhower Matrix
- System Architecture Diagram (created in Canva)

## Demo

**Video Walkthrough:** 
[VialTrack Project Walkthrough](https://drive.google.com/file/d/1ySRBd4PLPDBVNzGQQ-uplTHlz-cwlWqS/view?usp=sharing)

## **Author**

**Shailja Tyagi** — [GitHub](https://github.com/shailjatyagi-prog)
