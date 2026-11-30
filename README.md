# VialTrack

### Laboratory Sample Organization and Retrieval System

## The Problem
During my visit to the Cytokinetics laboratory in California, I learned how difficult it can be to organize and locate large quantities of laboratory samples. Inspired by this challenge and my interest in technology and biology, I developed VialTrack, a centralized digital system that makes laboratory sample organization, tracking, and retrieval faster and more efficient.

## Project Goal

VialTrack is a web-based laboratory inventory management system that allows researchers to register samples, organize them within a hierarchical storage structure, and quickly retrieve their exact locations. It also supports inventory management through sample editing, deletion, and restoration from an archive.

## How it Works
Include a "How It Works" section that gives a high-level summary of the project and embeds your system diagram as an image. If your architecture drifted from your plan during the build, update the diagram so it matches the final code.

VialTrack uses a Flask backend connected to an HTML and CSS web interface. Users can register laboratory samples, assign hierarchical storage locations, search by unique sample ID, and manage their inventory.

The application stores active sample records in `data/samples.text` and deleted sample records separately in `data/deleted_samples.text`. This allows users to remove samples from the active inventory while retaining the ability to restore them later.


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

## Step-by-step Instructions (Setup and Installation)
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

### 6. Example Run (Sample Registration)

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

### 7. Verify the Installation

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

- [x] Set up the Flask application and project structure
- [x] Develop the sample registration interface
- [x] Generate unique sample IDs
- [x] Implement file-based sample storage
- [x] Build hierarchical storage organization
- [x] Prevent duplicate storage locations
- [x] Implement sample search and retrieval
- [x] Develop the inventory dashboard
- [x] Display sample counts and recent records
- [x] Implement sample editing and deletion
- [x] Add input validation and confirmation prompts
- [x] Refine interface styling and responsiveness
- [x] Implement deleted-sample archive and restoration
- [x] Complete final testing and documentation
- [x] Record and publish the project walkthrough

## Future Improvements
- Sample movement history to track changes in storage locations
- Bulk sample import through CSV files
- Inventory analytics and storage capacity statistics
- Advanced search and filtering options
- Exportable inventory reports

## Project Documentation
- Eisenhower Matrix
- System Architecture Diagram (created in Canva)

## Demo
**Video Walkthrough:** 
[VialTrack Project Walkthrough](https://drive.google.com/file/d/1ySRBd4PLPDBVNzGQQ-uplTHlz-cwlWqS/view?usp=sharing)

## Author
Shailja Tyagi
