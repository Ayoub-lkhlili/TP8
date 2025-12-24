from pathlib import Path
from contextlib import contextmanager, ExitStack

# =========================
# Partie 1 — Gestion manuelle avec __enter__ et __exit__
# =========================
class TempFileWriter:
    """Écrit dans un fichier temporaire puis le supprime automatiquement."""
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        print(f"[INFO] Fichier temporaire créé: {self.filepath}")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        print(f"[INFO] Fichier temporaire fermé: {self.filepath}")
        self.filepath.unlink()
        print(f"[INFO] Fichier temporaire supprimé: {self.filepath}")
        # Ne masque pas les exceptions
        return False


# =========================
# Partie 2 — Utilisation de contextlib.contextmanager
# =========================
@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")
    print(f"[INFO] Fichier temporaire créé: {path}")
    try:
        yield f
    finally:
        f.close()
        print(f"[INFO] Fichier temporaire fermé: {path}")
        path.unlink()
        print(f"[INFO] Fichier temporaire supprimé: {path}")


# =========================
# Partie 3 — Multiples ressources avec ExitStack
# =========================
def write_multiple_files(paths, content="test\n"):
    """Ouvre plusieurs fichiers et les ferme tous même en cas d'erreur."""
    with ExitStack() as stack:
        files = [stack.enter_context(open(p, "w")) for p in paths]
        print(f"[INFO] Fichiers ouverts: {paths}")
        for f in files:
            f.write(content)
        print(f"[INFO] Contenu écrit dans tous les fichiers")
    print(f"[INFO] Tous les fichiers fermés automatiquement")


# =========================
# Exemple d’utilisation
# =========================
if __name__ == "__main__":
    # Partie 1
    print("\n=== Partie 1 — __enter__ / __exit__ ===")
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")

    # Partie 2
    print("\n=== Partie 2 — contextmanager ===")
    with temp_file() as f:
        f.write("Autre test\n")

    # Partie 3
    print("\n=== Partie 3 — ExitStack ===")
    paths = ["a.txt", "b.txt", "c.txt"]
    write_multiple_files(paths)
