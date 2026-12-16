"""Put the vault back to its starting state:  python reset_vault.py"""
import pathlib, shutil
HERE = pathlib.Path(__file__).resolve().parent
if (HERE / "vault").exists():
    shutil.rmtree(HERE / "vault")
shutil.copytree(HERE / "vault_pristine", HERE / "vault")
if (HERE / "logs").exists():
    shutil.rmtree(HERE / "logs")
print("vault reset:", len(list((HERE / "vault").rglob("*.md"))), "notes")
