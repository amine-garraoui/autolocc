package tn.esprit.autoloc.autolocapi.controllers;

import lombok.AllArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.autoloc.autolocapi.domain.CategorieVehicule;
import tn.esprit.autoloc.autolocapi.domain.Vehicule;
import tn.esprit.autoloc.autolocapi.service.IVehiculeService;

import java.math.BigDecimal;
import java.util.List;

@RestController
@AllArgsConstructor
@RequestMapping("vehicule")
public class VehiculeController {
    private final IVehiculeService vehiculeService;

    @PostMapping
    public Vehicule ajouterVehicule(@RequestBody Vehicule vehicule) {
        return vehiculeService.ajouterVehicule(vehicule);
    }

    @PutMapping
    public Vehicule modifierVehicule(@RequestBody Vehicule vehicule) {
        return vehiculeService.modifierVehicule(vehicule);
    }

    @GetMapping
    public List<Vehicule> getall() {
        return vehiculeService.consulterVehicules();

    }

    @GetMapping("/marque")
    public List<Vehicule> rechercherParMarque(@RequestParam String marque) {
        return vehiculeService.rechercherVehiculesParMarque(marque);
    }

    // 2. GET /vehicule/categorie?categorie=SUV
    @GetMapping("/categorie")
    public List<Vehicule> rechercherParCategorie(@RequestParam CategorieVehicule categorie) {
        return vehiculeService.rechercherVehiculesParCategorie(categorie);
    }

    // 3. GET /vehicule/disponibles
    @GetMapping("/disponibles")
    public List<Vehicule> rechercherDisponibles() {
        return vehiculeService.rechercherVehiculesDisponibles();
    }

    // 5. GET /vehicule/marque-contient?chaine=oyo
    @GetMapping("/marque-contient")
    public List<Vehicule> rechercherParMarqueContenant(@RequestParam String chaine) {
        return vehiculeService.rechercherVehiculesParMarqueContenant(chaine);
    }

    // 6. GET /vehicule/modele-commence?prefixe=Cor
    @GetMapping("/modele-commence")
    public List<Vehicule> rechercherParModeleCommencantPar(@RequestParam String prefixe) {
        return vehiculeService.rechercherVehiculesParModeleCommencantPar(prefixe);
    }

    // 8. GET /vehicule/tarif-superieur?tarif=100
    @GetMapping("/tarif-superieur")
    public List<Vehicule> rechercherTarifSuperieur(@RequestParam(defaultValue = "100") BigDecimal tarif) {
        return vehiculeService.rechercherVehiculesTarifSuperieurA(tarif);
    }

    // 9. GET /vehicule/tarif-inferieur?tarif=50
    @GetMapping("/tarif-inferieur")
    public List<Vehicule> rechercherTarifInferieur(@RequestParam(defaultValue = "50") BigDecimal tarif) {
        return vehiculeService.rechercherVehiculesTarifInferieurA(tarif);
    }

    // 10. GET /vehicule/tarif-superieur-egal?tarif=80
    @GetMapping("/tarif-superieur-egal")
    public List<Vehicule> rechercherTarifSuperieurOuEgal(@RequestParam(defaultValue = "80") BigDecimal tarif) {
        return vehiculeService.rechercherVehiculesTarifSuperieurOuEgalA(tarif);
    }

    // 11. GET /vehicule/disponibles/marque?marque=Toyota
    @GetMapping("/disponibles/marque")
    public List<Vehicule> rechercherDisponiblesParMarque(@RequestParam String marque) {
        return vehiculeService.rechercherVehiculesDisponiblesParMarque(marque);
    }

    // 12. GET /vehicule/suv-ou-berline
    @GetMapping("/suv-ou-berline")
    public List<Vehicule> rechercherSuvOuBerline() {
        return vehiculeService.rechercherVehiculesSuvOuBerline();
    }

    // 13. GET /vehicule/marque-tarif-inferieur?marque=Toyota&tarif=100
    @GetMapping("/marque-tarif-inferieur")
    public List<Vehicule> rechercherParMarqueEtTarifInferieur(@RequestParam String marque,
                                                               @RequestParam(defaultValue = "100") BigDecimal tarif) {
        return vehiculeService.rechercherVehiculesParMarqueEtTarifInferieurA(marque, tarif);
    }

    // 17. GET /vehicule/disponibles/tarif-croissant
    @GetMapping("/disponibles/tarif-croissant")
    public List<Vehicule> disponiblesParTarifCroissant() {
        return vehiculeService.consulterVehiculesDisponiblesParTarifCroissant();
    }

    // 18. GET /vehicule/tarif-decroissant
    @GetMapping("/tarif-decroissant")
    public List<Vehicule> parTarifDecroissant() {
        return vehiculeService.consulterVehiculesParTarifDecroissant();
    }

    @GetMapping("/getById/{idVehicule}")
    public Vehicule getByIdVehicule(@PathVariable Long idVehicule) {
        return vehiculeService.consulterVehiculeById(idVehicule);

    }
    @DeleteMapping("/delete/{idVehicule}")
    public void supprimerVehicule(@PathVariable Long idVehicule) {
        vehiculeService.supprimerVehiculeById(idVehicule);
    }



}
