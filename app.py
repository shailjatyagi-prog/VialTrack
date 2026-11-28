
# import flask tools to create the web application and handle user requests
from flask import Flask, render_template, request, redirect, url_for

# import os to manage file paths and check whether files exist
import os

# import uuid to generate unique IDs for registered samples
import uuid

app = Flask(__name__)

DATA_FILE = os.path.join("data", "samples.text")


# read and organize all saved sample records
def get_samples():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        records = file.read().split("------------------------------")

    samples = []

    for record in records:
        sample = {}

        # extract information from each saved record
        for line in record.strip().splitlines():
            if ": " in line:
                key, value = line.split(": ", 1)
                sample[key] = value

        # skip records without sample information
        if not sample.get("Sample Type"):
            continue

        # organize older storage location records
        storage_location = sample.get("Storage Location")

        if not storage_location:
            location_parts = [
                sample.get("Incubator"),
                sample.get("Shelf"),
                sample.get("Rack"),
                sample.get("Box"),
                sample.get("Position")
            ]

            if all(location_parts):
                storage_location = " / ".join(location_parts)
            else:
                storage_location = "Not recorded"

        # organize sample information
        samples.append({
            "sample_id": sample.get("Sample ID", "Not assigned"),
            "sample_type": sample.get("Sample Type", "Not recorded"),
            "description": sample.get("Description", "Not recorded"),
            "storage_location": storage_location
        })

    return samples

# save all sample records to the data file
def save_samples(samples):
    with open(DATA_FILE, "w") as file:
        for sample in samples:
            file.write(
                f"Sample ID: {sample['sample_id']}\n"
                f"Sample Type: {sample['sample_type']}\n"
                f"Description: {sample['description']}\n"
                f"Storage Location: {sample['storage_location']}\n"
                "------------------------------\n"
            )

# check if a storage location is already occupied
def location_exists(location):
    if not os.path.exists(DATA_FILE):
        return False

    with open(DATA_FILE, "r") as file:
        content = file.read()

    # check new-format records
    if f"Storage Location: {location}" in content:
        return True

    # check older-format records
    location_parts = [part.strip() for part in location.split("/")]

    incubator, shelf, rack, box, position = location_parts

    old_format_location = (
        f"Incubator: {incubator}\n"
        f"Shelf: {shelf}\n"
        f"Rack: {rack}\n"
        f"Box: {box}\n"
        f"Position: {position}"
    )

    return old_format_location in content


# find a sample using its unique ID
def find_sample(sample_id):
    for sample in get_samples():
        if sample["sample_id"].upper() == sample_id.upper():
            if sample["sample_id"] == "Not assigned":
                continue

            return sample

    return None


# homepage dashboard
@app.route("/")
def home():
    samples = get_samples()

    # calculate inventory statistics
    total_samples = len(samples)

    tracked_ids = sum(
        1 for sample in samples
        if sample["sample_id"] != "Not assigned"
    )

    occupied_locations = sum(
        1 for sample in samples
        if sample["storage_location"] != "Not recorded"
    )

    # display the three most recently saved records
    recent_samples = list(reversed(samples))[:3]

    return render_template(
        "index.html",
        total_samples=total_samples,
        tracked_ids=tracked_ids,
        occupied_locations=occupied_locations,
        recent_samples=recent_samples
    )

# display all registered samples
@app.route("/inventory")
def inventory():
    samples = get_samples()

    return render_template(
        "inventory.html",
        samples=samples
    )

# sample registration form
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        # collect sample information from the form
        sample = {
            "sample_id": str(uuid.uuid4())[:8].upper(),
            "sample_type": request.form.get("sample_type"),
            "description": request.form.get("description"),
            "incubator": request.form.get("incubator"),
            "shelf": request.form.get("shelf"),
            "rack": request.form.get("rack"),
            "box": request.form.get("box"),
            "position": request.form.get("position")
        }

        # organize storage location into one format
        sample["storage_location"] = (
            f"{sample['incubator']} / "
            f"{sample['shelf']} / "
            f"{sample['rack']} / "
            f"{sample['box']} / "
            f"{sample['position']}"
        )

        # check if the storage location is already occupied
        if location_exists(sample["storage_location"]):
            return render_template(
                "register.html",
                submitted=False,
                error="This storage location is already occupied. Please choose another location."
            )

        # save sample information to the data file
        with open(DATA_FILE, "a") as file:
            file.write(
                f"\nSample ID: {sample['sample_id']}\n"
                f"Sample Type: {sample['sample_type']}\n"
                f"Description: {sample['description']}\n"
                f"Storage Location: {sample['storage_location']}\n"
                "------------------------------\n"
            )

        # display successful registration confirmation
        return render_template(
            "register.html",
            submitted=True,
            sample=sample
        )

    return render_template("register.html", submitted=False)

# edit an existing sample
@app.route("/edit/<sample_id>", methods=["GET", "POST"])
def edit_sample(sample_id):
    samples = get_samples()

    sample = next(
        (item for item in samples if item["sample_id"].upper() == sample_id.upper()),
        None
    )

    if not sample:
        return "Sample not found", 404

    if request.method == "POST":
        sample_type = request.form.get("sample_type", "").strip()
        description = request.form.get("description", "").strip()
        storage_location = request.form.get("storage_location", "").strip()

        location_parts = [part.strip() for part in storage_location.split("/")]

        if not sample_type or not storage_location or len(location_parts) != 5 or not all(location_parts):
            return render_template(
                "edit.html",
                sample=sample,
                error="Please enter a sample type and all five storage location parts."
            )

        # check whether another sample uses this location
        for other_sample in samples:
            if other_sample["sample_id"] != sample["sample_id"]:
                if other_sample["storage_location"].lower() == storage_location.lower():
                    return render_template(
                        "edit.html",
                        sample=sample,
                        error="This storage location is already occupied."
                    )

        # update the selected sample
        sample["sample_type"] = sample_type
        sample["description"] = description
        sample["storage_location"] = " / ".join(location_parts)

        # save the updated inventory
        save_samples(samples)

        return redirect(url_for("inventory"))

    return render_template("edit.html", sample=sample)

# delete an existing sample
@app.route("/delete/<sample_id>", methods=["POST"])
def delete_sample(sample_id):
    samples = get_samples()

    updated_samples = [
        sample for sample in samples
        if sample["sample_id"].upper() != sample_id.upper()
    ]

    if len(updated_samples) == len(samples):
        return "Sample not found", 404

    save_samples(updated_samples)

    return redirect(url_for("inventory"))

# search for a registered sample
@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "POST":
        sample_id = request.form.get("sample_id", "").strip()
        sample = find_sample(sample_id)

        if sample:
            return render_template("search.html", sample=sample)

        return render_template(
            "search.html",
            error="No sample was found with that ID. Please check the ID and try again."
        )

    return render_template("search.html")


# run the flask application
if __name__ == "__main__":
    app.run(debug=True)
