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

The minimum viable product (MVP) will include:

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

Before installing VialTrack, make sure you have:

- Python 3 installed.
- Git installed.
- A web browser.

Verify Python and Git are installed by running:

```bash
python3 --version
git --version
```


Write step-by-step setup instructions for someone new to clone your repo and run it in its current state. This should include whatever a grader needs to install, as well as the commands they need in order to be able to run it. This section should also include at least one example of your project running  and some example input and output.

### Managing Samples

From the inventory page, users can:

- View all registered samples and their storage locations.
- Edit sample types, descriptions, and storage locations.
- Delete samples from the active inventory.
- Open the deleted-samples archive.
- Restore archived samples to the active inventory.

## Roadmap

- [x] Set up the Flask application and project structure.
- [x] Develop the sample registration interface.
- [x] Generate unique sample IDs.
- [x] Implement file-based sample storage.
- [x] Build hierarchical storage organization.
- [x] Prevent duplicate storage locations.
- [x] Implement sample search and retrieval.
- [x] Develop the inventory dashboard.
- [x] Display sample counts and recent records.
- [x] Implement sample editing and deletion.
- [x] Add input validation and confirmation prompts.
- [x] Refine interface styling and responsiveness.
- [x] Implement deleted-sample archive and restoration.
- [ ] Complete final testing and documentation.
- [ ] Record and publish the project walkthrough.

## Future Improvements
- Sample movement history to track changes in storage locations.
- Bulk sample import through CSV files.
- Inventory analytics and storage capacity statistics.
- Advanced search and filtering options.
- Exportable inventory reports.

## Project Documentation
- Eisenhower Matrix
- System Architecture Diagram

## Demo

**Video Walkthrough:** ADD MY LINK HERE 

## Author
Shailja Tyagi
