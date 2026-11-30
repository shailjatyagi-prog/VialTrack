
# import flask tools to create the web application and handle user requests
from flask import Flask, render_template, request, redirect, url_for

# import os to manage file paths and check whether files exist
import os

# import uuid to generate unique IDs for registered samples
import uuid

app = Flask(__name__)

DATA_FILE = os.path.join("data", "samples.text")
ARCHIVE_FILE = os.path.join("data", "deleted_samples.text")


# read and organize saved sample records from a file
def get_samples(file_path=DATA_FILE):
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        records = file.read().split("------------------------------")

    samples = []

    for record in records:
        sample = {}

        for line in record.strip().splitlines():
            if ": " in line:
                key, value = line.split(": ", 1)
                sample[key] = value

        if not sample.get("Sample Type"):
            continue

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

        samples.append({
            "sample_id": sample.get("Sample ID", "Not assigned"),
            "sample_type": sample.get("Sample Type", "Not recorded"),
            "description": sample.get("Description", "Not recorded"),
            "storage_location": storage_location
        })

    return samples


# save sample records to a file
def save_samples(samples, file_path=DATA_FILE):
    with open(file_path, "w") as file:
        for sample in samples:
            file.write(
                f"Sample ID: {sample['sample_id']}\n"
                f"Sample Type: {sample['sample_type']}\n"
                f"Description: {sample['description']}\n"
                f"Storage Location: {sample['storage_location']}\n"
                "------------------------------\n"
            )


# retrieve archived samples
def get_archived_samples():
    return get_samples(ARCHIVE_FILE)


# save archived samples
def save_archived_samples(samples):
    save_samples(samples, ARCHIVE_FILE)


# check if a storage location is already occupied
def location_exists(location):
    if not os.path.exists(DATA_FILE):
        return False

    with open(DATA_FILE, "r") as file:
        content = file.read()

    if f"Storage Location: {location}" in content:
        return True

    location_parts = [part.strip() for part in location.split("/")]

    if len(location_parts) != 5:
        return False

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

    total_samples = len(samples)

    tracked_ids = sum(
        1 for sample in samples
        if sample["sample_id"] != "Not assigned"
    )

    occupied_locations = sum(
        1 for sample in samples
        if sample["storage_location"] != "Not recorded"
    )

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


# display archived samples
@app.route("/archive")
def archive():
    samples = get_archived_samples()

    return render_template(
        "archive.html",
        samples=samples
    )


# sample registration form
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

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

        sample["storage_location"] = (
            f"{sample['incubator']} / "
            f"{sample['shelf']} / "
            f"{sample['rack']} / "
            f"{sample['box']} / "
            f"{sample['position']}"
        )

        if location_exists(sample["storage_location"]):
            return render_template(
                "register.html",
                submitted=False,
                error="This storage location is already occupied. Please choose another location."
            )

        with open(DATA_FILE, "a") as file:
            file.write(
                f"\nSample ID: {sample['sample_id']}\n"
                f"Sample Type: {sample['sample_type']}\n"
                f"Description: {sample['description']}\n"
                f"Storage Location: {sample['storage_location']}\n"
                "------------------------------\n"
            )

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

        for other_sample in samples:
            if other_sample["sample_id"] != sample["sample_id"]:
                if other_sample["storage_location"].lower() == storage_location.lower():
                    return render_template(
                        "edit.html",
                        sample=sample,
                        error="This storage location is already occupied."
                    )

        sample["sample_type"] = sample_type
        sample["description"] = description
        sample["storage_location"] = " / ".join(location_parts)

        save_samples(samples)

        return redirect(url_for("inventory"))

    return render_template("edit.html", sample=sample)


# move a sample into the deleted-samples archive
@app.route("/delete/<sample_id>", methods=["POST"])
def delete_sample(sample_id):
    samples = get_samples()

    sample = next(
        (item for item in samples if item["sample_id"].upper() == sample_id.upper()),
        None
    )

    if not sample:
        return "Sample not found", 404

    archived_samples = get_archived_samples()
    archived_samples.append(sample)

    # save the sample in the archive before removing it from inventory
    save_archived_samples(archived_samples)

    updated_samples = [
        item for item in samples
        if item["sample_id"].upper() != sample_id.upper()
    ]

    save_samples(updated_samples)

    return redirect(url_for("inventory"))


# restore an archived sample to the active inventory
@app.route("/restore/<sample_id>", methods=["POST"])
def restore_sample(sample_id):
    archived_samples = get_archived_samples()
    active_samples = get_samples()

    sample = next(
        (item for item in archived_samples if item["sample_id"].upper() == sample_id.upper()),
        None
    )

    if not sample:
        return "Archived sample not found", 404

    # prevent duplicate sample IDs
    if any(
        item["sample_id"].upper() == sample["sample_id"].upper()
        for item in active_samples
    ):
        return render_template(
            "archive.html",
            samples=archived_samples,
            error="This sample ID already exists in the active inventory."
        )

    # check whether the original storage location is still available
    if sample["storage_location"] != "Not recorded":
        location_taken = any(
            item["storage_location"].strip().lower()
            == sample["storage_location"].strip().lower()
            for item in active_samples
        )

        if location_taken:
            return render_template(
                "archive.html",
                samples=archived_samples,
                error="The original storage location is occupied. Please free that location before restoring this sample."
            )

    # restore the sample to the active inventory
    active_samples.append(sample)
    save_samples(active_samples)

    # remove the restored sample from the archive
    updated_archive = [
        item for item in archived_samples
        if item["sample_id"].upper() != sample_id.upper()
    ]

    save_archived_samples(updated_archive)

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


# Run the Flask application on port 5001
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
