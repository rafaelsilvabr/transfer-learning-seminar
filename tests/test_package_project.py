"""Running a notebook locally must not add its downloaded data to the bundle."""
import zipfile
from tools import package_project


def test_package_excludes_notebook_runtime_data(tmp_path, monkeypatch):
    files = {
        "README.md": b"Learning material",
        "notebooks/demo.ipynb": b'{"cells": []}',
        "presentation/slides.pptx": b"presentation fixture",
        "demo/index.html": b"demo fixture",
        "notebooks/.transfer_learning_lab_example/data/test.jpg": b"downloaded photo",
        "notebooks/.transfer_learning_lab_example/training_env/private.txt": b"runtime",
        "notebooks/.ipynb_checkpoints/demo-checkpoint.ipynb": b"local autosave",
    }
    for name, content in files.items():
        path = tmp_path/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    monkeypatch.setattr(package_project, "ROOT", tmp_path)
    monkeypatch.setattr(package_project, "FILES", ["README.md"])
    monkeypatch.setattr(package_project, "DIRECTORIES", ["notebooks", "presentation", "demo"])
    package_project.package()
    with zipfile.ZipFile(tmp_path/"dist/transfer-learning-seminar.zip") as archive:
        assert set(archive.namelist()) == {
            "transfer-learning-seminar/README.md",
            "transfer-learning-seminar/notebooks/demo.ipynb",
            "transfer-learning-seminar/presentation/slides.pptx",
            "transfer-learning-seminar/demo/index.html",
        }
