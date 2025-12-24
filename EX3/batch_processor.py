import csv
from datetime import datetime
from pathlib import Path

class BatchProcessor:
    """
    Gestionnaire de contexte pour traiter un fichier CSV en batch
    et journaliser automatiquement les opérations.
    """

    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = Path(csv_path)
        self.log_path = Path(log_path)
        self.csv_file = None
        self.log_file = None

    def __enter__(self):
        # Ouverture du fichier CSV en lecture
        try:
            self.csv_file = self.csv_path.open("r", newline="", encoding="utf-8")
        except FileNotFoundError:
            raise FileNotFoundError(f"Le fichier CSV '{self.csv_path}' est introuvable.")

        # Ouverture du fichier log en append
        self.log_file = self.log_path.open("a", encoding="utf-8")
        self._log(f"Démarrage du traitement du fichier {self.csv_path}")
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        # Journalisation de la fin de traitement ou exception
        if exc_type:
            self._log(f"Erreur pendant le traitement : {exc_type.__name__} — {exc_value}")
        else:
            self._log(f"Fin du traitement du fichier {self.csv_path}")

        # Fermeture des fichiers
        if self.csv_file:
            self.csv_file.close()
        if self.log_file:
            self.log_file.close()

        # Ne masque pas l’exception
        return False

    def _log(self, message):
        timestamp = datetime.now()
        log_message = f"[{timestamp}] {message}\n"
        self.log_file.write(log_message)
        print(log_message.strip())  # affichage console

    def process(self, transform_func=None):
        """
        Traite chaque ligne du CSV.
        Optionnel : appliquer une fonction de transformation sur chaque ligne.
        """
        reader = csv.reader(self.csv_file)
        for i, row in enumerate(reader, start=1):
            if not row:
                continue  # ignorer les lignes vides
            try:
                processed = row if transform_func is None else transform_func(row)
                self._log(f"Ligne {i} traitée : {processed}")
            except Exception as e:
                self._log(f"Erreur traitement ligne {i}: {e}")
if __name__ == "__main__":
    # Exemple de fonction de transformation
    def transformer(row):
        # Simuler une opération : concaténation des colonnes
        return " | ".join(row).upper()

    # Créer un CSV de test
    with open("operations.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["op1", "100"])
        writer.writerow(["op2", "200"])
        writer.writerow(["op3", "300"])

    # Utilisation du gestionnaire de contexte
    with BatchProcessor("operations.csv") as bp:
        bp.process(transformer)
