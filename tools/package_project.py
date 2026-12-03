"""Empacota somente fontes e artefatos públicos pequenos, sem dados ou pesos."""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRECTORIES = ["src", "configs", "notebooks", "tests", "docs", "presentation", "tools", "demo", ".github",
               "results/metrics", "results/figures", "results/archive"]
FILES = ["README.md", "requirements.txt", "requirements-notebook.txt", ".gitignore", ".gitattributes", "LICENSE", "THIRD_PARTY.md", "pytest.ini", "results/REPORT.md"]


def package():
    target = ROOT / "dist/transfer-learning-seminar.zip"
    target.parent.mkdir(exist_ok=True)
    sources = [ROOT / name for name in FILES]
    for folder in DIRECTORIES:
        sources += [p for p in (ROOT / folder).rglob("*") if p.is_file()
                    and "__pycache__" not in p.parts and p.suffix != ".pyc"
                    and not any(part.startswith(".transfer_learning_lab_") or
                                part in {".ipynb_checkpoints", "training_env"}
                                for part in p.relative_to(ROOT).parts)
                    and not p.name.endswith(".inspect.ndjson")]
    assert all(p.is_file() for p in sources)
    assert all(p.suffix not in (".h5", ".keras", ".jpg") for p in sources)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for source in sorted(set(sources)):
            archive.write(source, Path("transfer-learning-seminar") / source.relative_to(ROOT))
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(set(sources))
        assert "transfer-learning-seminar/presentation/slides.pptx" in archive.namelist()
        assert "transfer-learning-seminar/demo/index.html" in archive.namelist()
    print(json.dumps({"path": str(target), "files": len(set(sources)), "bytes": target.stat().st_size}))


if __name__ == "__main__":
    package()
