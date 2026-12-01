package tn.esprit.autoloc.autolocapi.service;

import lombok.AllArgsConstructor;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;
import tn.esprit.autoloc.autolocapi.domain.CategorieVehicule;
import tn.esprit.autoloc.autolocapi.domain.StatutVehicule;
import tn.esprit.autoloc.autolocapi.domain.Vehicule;
import tn.esprit.autoloc.autolocapi.repository.VehiculeRepository;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

@Service
@AllArgsConstructor
public class IVehiculeServiceImp implements IVehiculeService {

    private final VehiculeRepository vehiculeRepository;

    @Override
    public Vehicule ajouterVehicule(Vehicule vehicule) {
        return vehiculeRepository.save(vehicule);
    }

    @Override
    public Vehicule modifierVehicule(Vehicule vehicule) {
        return vehiculeRepository.save(vehicule);
    }

    @Override
    public List<Vehicule> consulterVehicules() {
        return vehiculeRepository.findAll();
    }

    @Override
    public List<Vehicule> rechercherVehiculesParMarque(String marque) {
        return vehiculeRepository.findByMarque(marque);
    }

    // 2
    @Override
    public List<Vehicule> rechercherVehiculesParCategorie(CategorieVehicule categorie) {
        return vehiculeRepository.findByCategorie(categorie);
    }

    // 3
    @Override
    public List<Vehicule> rechercherVehiculesDisponibles() {
        return vehiculeRepository.findByStatut(StatutVehicule.DISPONIBLE);
    }

    // 5
    @Override
    public List<Vehicule> rechercherVehiculesParMarqueContenant(String chaine) {
        return vehiculeRepository.findByMarqueContaining(chaine);
    }

    // 6
    @Override
    public List<Vehicule> rechercherVehiculesParModeleCommencantPar(String prefixe) {
        return vehiculeRepository.findByModeleStartingWith(prefixe);
    }

    // 8
    @Override
    public List<Vehicule> rechercherVehiculesTarifSuperieurA(BigDecimal tarif) {
        return vehiculeRepository.findByTarifJournalierGreaterThan(tarif);
    }

    // 9
    @Override
    public List<Vehicule> rechercherVehiculesTarifInferieurA(BigDecimal tarif) {
        return vehiculeRepository.findByTarifJournalierLessThan(tarif);
    }

    // 10
    @Override
    public List<Vehicule> rechercherVehiculesTarifSuperieurOuEgalA(BigDecimal tarif) {
        return vehiculeRepository.findByTarifJournalierGreaterThanEqual(tarif);
    }

    // 11
    @Override
    public List<Vehicule> rechercherVehiculesDisponiblesParMarque(String marque) {
        return vehiculeRepository.findByMarqueAndStatut(marque, StatutVehicule.DISPONIBLE);
    }

    // 12
    @Override
    public List<Vehicule> rechercherVehiculesSuvOuBerline() {
        return vehiculeRepository.findByCategorieOrCategorie(CategorieVehicule.SUV, CategorieVehicule.BERLINE);
    }

    // 13
    @Override
    public List<Vehicule> rechercherVehiculesParMarqueEtTarifInferieurA(String marque, BigDecimal tarif) {
        return vehiculeRepository.findByMarqueAndTarifJournalierLessThan(marque, tarif);
    }

    // 17
    @Override
    public List<Vehicule> consulterVehiculesDisponiblesParTarifCroissant() {
        return vehiculeRepository.findByStatutOrderByTarifJournalierAsc(StatutVehicule.DISPONIBLE);
    }

    // 18
    @Override
    public List<Vehicule> consulterVehiculesParTarifDecroissant() {
        return vehiculeRepository.findAllByOrderByTarifJournalierDesc();
    }

    @Override
    public Vehicule consulterVehiculeById(Long idVehicule) {
        return vehiculeRepository.findById(idVehicule).orElse(null);
    }

    @Override
    public void supprimerVehiculeById(Long idVehicule) {
        vehiculeRepository.deleteById(idVehicule);
    }

    @Scheduled(initialDelay = 5000, fixedRate = 60000)
    public void actualiserEtatVehicules() {
        List<Vehicule> vehicules = vehiculeRepository.findAll();
        System.out.println("Nombre total de véhicules : " + vehicules.size());
        System.out.println("Date et heure d'actualisation : " + LocalDateTime.now());
    }

    @Scheduled(cron = "0 0 9 * * MON")
    public void genererRapportVehicules() {
        List<Vehicule> vehicules = vehiculeRepository.findAll();
        System.out.println("===== Rapport véhicules =====");
        System.out.println("Nombre total de véhicules : " + vehicules.size());
        System.out.println("Date et heure de génération : " + LocalDateTime.now());
    }
}
