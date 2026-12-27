import nbformat
from pathlib import Path
import base64

notebook = Path("notebooks/01_dataset_understanding.ipynb")
output_folder = Path("Plots")
output_folder.mkdir(exist_ok=True)

nb = nbformat.read(notebook, as_version=4)

count = 0

for cell in nb.cells:
    if cell.cell_type == "code":
        for output in cell.get("outputs", []):
            data = output.get("data", {})
            if "image/png" in data:
                count += 1
                image_data = data["image/png"]

                if isinstance(image_data, list):
                    image_data = "".join(image_data)

                filename = output_folder / f"eda_plot_{count:02d}.png"
                filename.write_bytes(base64.b64decode(image_data))

print(f"Extracted {count} graphs into the Plots folder.")