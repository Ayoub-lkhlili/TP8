from datetime import datetime
from contextlib import ExitStack

# =========================
# Partie 1 — Classe ConnectionManager
# =========================
class ConnectionManager:
    """Simule une connexion à un service externe."""
    def __init__(self, service_name):
        self.service_name = service_name
        self.connected = False

    def __enter__(self):
        self.connected = True
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connected = False
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")
        if exc_type:
            print(f"[ALERTE] Erreur détectée : {exc_type.__name__} — {exc_value}")
        # Ne masque pas l'exception
        return False


# =========================
# Partie 2 — Composition avec ExitStack et fichiers logs
# =========================
def effectuer_tache(service_name, log_file="log.txt"):
    """Ouvre simultanément un fichier de log et une connexion, effectue une tâche."""
    with ExitStack() as stack:
        log = stack.enter_context(open(log_file, "a"))
        conn = stack.enter_context(ConnectionManager(service_name))

        # Écriture dans le fichier log
        log.write(f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n")
        print(f"[INFO] Log écrit pour {conn.service_name}")


# =========================
# Partie 3 — Simulation d’erreur
# =========================
def simulation_erreur(service_name, log_file="log.txt"):
    """Provoque une exception pour montrer que tout est correctement fermé."""
    try:
        with ExitStack() as stack:
            log = stack.enter_context(open(log_file, "a"))
            conn = stack.enter_context(ConnectionManager(service_name))
            # Provoquer une exception
            raise RuntimeError("Erreur de traitement simulée")
    except RuntimeError as e:
        print(f"[EXCEPTION ATTRAPÉE] {e}")


# =========================
# Exemple d’utilisation
# =========================
if __name__ == "__main__":
    print("\n=== Exécution normale ===")
    effectuer_tache("Serveur X")

    print("\n=== Simulation d’erreur ===")
    simulation_erreur("Base Y")

    # Vérification du contenu du fichier log
    print("\n=== Contenu du fichier log ===")
    with open("log.txt", "r") as f:
        for ligne in f:
            print(ligne.strip())
