package tn.esprit.autoloc.autolocapi.service;

import tn.esprit.autoloc.autolocapi.domain.CategorieVehicule;
import tn.esprit.autoloc.autolocapi.domain.Vehicule;

import java.math.BigDecimal;

import java.util.List;

public interface IVehiculeService {
    Vehicule ajouterVehicule(Vehicule vehicule);
    Vehicule modifierVehicule(Vehicule vehicule);
    List<Vehicule> consulterVehicules();
    List<Vehicule> rechercherVehiculesParMarque(String marque);
    List<Vehicule> rechercherVehiculesParCategorie(CategorieVehicule categorie);
    List<Vehicule> rechercherVehiculesDisponibles();
    List<Vehicule> rechercherVehiculesParMarqueContenant(String chaine);
    List<Vehicule> rechercherVehiculesParModeleCommencantPar(String prefixe);
    List<Vehicule> rechercherVehiculesTarifSuperieurA(BigDecimal tarif);
    List<Vehicule> rechercherVehiculesTarifInferieurA(BigDecimal tarif);
    List<Vehicule> rechercherVehiculesTarifSuperieurOuEgalA(BigDecimal tarif);
    List<Vehicule> rechercherVehiculesDisponiblesParMarque(String marque);
    List<Vehicule> rechercherVehiculesSuvOuBerline();
    List<Vehicule> rechercherVehiculesParMarqueEtTarifInferieurA(String marque, BigDecimal tarif);
    List<Vehicule> consulterVehiculesDisponiblesParTarifCroissant();
    List<Vehicule> consulterVehiculesParTarifDecroissant();
    Vehicule consulterVehiculeById(Long idVehicule);
    void supprimerVehiculeById(Long idVehicule);
}
