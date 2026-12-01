package tn.esprit.autoloc.autolocapi.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tn.esprit.autoloc.autolocapi.domain.CategorieVehicule;
import tn.esprit.autoloc.autolocapi.domain.StatutVehicule;
import tn.esprit.autoloc.autolocapi.domain.Vehicule;

import java.math.BigDecimal;
import java.util.List;

public interface VehiculeRepository extends JpaRepository<Vehicule, Long> {

    // Partie I - Recherches simples
    // 1. Vehicules d'une marque precise (keyword : aucun, egalite)
    List<Vehicule> findByMarque(String marque);

    // 2. Vehicules d'une categorie donnee
    List<Vehicule> findByCategorie(CategorieVehicule categorie);

    // 3. Vehicules ayant un statut donne (le service passe DISPONIBLE)
    List<Vehicule> findByStatut(StatutVehicule statut);

    // Partie II - Recherches partielles
    // 5. Marque contenant une chaine (keyword : Containing -> LIKE %x%)
    List<Vehicule> findByMarqueContaining(String chaine);

    // 6. Modele commencant par une chaine (keyword : StartingWith -> LIKE x%)
    List<Vehicule> findByModeleStartingWith(String prefixe);

    // Partie III - Comparaisons numeriques
    // 8. Tarif superieur a une valeur (keyword : GreaterThan -> >)
    List<Vehicule> findByTarifJournalierGreaterThan(BigDecimal tarif);

    // 9. Tarif inferieur a une valeur (keyword : LessThan -> <)
    List<Vehicule> findByTarifJournalierLessThan(BigDecimal tarif);

    // 10. Tarif superieur ou egal a une valeur (keyword : GreaterThanEqual -> >=)
    List<Vehicule> findByTarifJournalierGreaterThanEqual(BigDecimal tarif);

    // Partie IV - Combinaison de plusieurs criteres
    // 11. Marque donnee ET statut donne (keyword : And)
    List<Vehicule> findByMarqueAndStatut(String marque, StatutVehicule statut);

    // 12. Categorie A OU categorie B (keyword : Or)
    List<Vehicule> findByCategorieOrCategorie(CategorieVehicule categorie1, CategorieVehicule categorie2);

    // 13. Marque donnee ET tarif inferieur a une valeur (keywords : And + LessThan)
    List<Vehicule> findByMarqueAndTarifJournalierLessThan(String marque, BigDecimal tarif);

    // Partie VI - Tri des resultats
    // 17. Vehicules d'un statut donne tries par tarif croissant (keyword : OrderBy...Asc)
    List<Vehicule> findByStatutOrderByTarifJournalierAsc(StatutVehicule statut);

    // 18. Tous les vehicules tries par tarif decroissant (keyword : OrderBy...Desc)
    List<Vehicule> findAllByOrderByTarifJournalierDesc();
}
