package tn.esprit.autoloc.autolocapi.controllers;

import lombok.AllArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.autoloc.autolocapi.domain.Agence;
import tn.esprit.autoloc.autolocapi.service.IAgenceService;

import java.util.List;

@RestController
@AllArgsConstructor
@RequestMapping("agence")
public class AgenceController {
    private final IAgenceService agenceService;

    @PostMapping
    public Agence ajouterAgence(@RequestBody Agence agence) {
        return agenceService.ajouterAgence(agence);
    }

    @PutMapping
    public Agence modifierAgence(@RequestBody Agence agence) {
        return agenceService.modifierAgence(agence);
    }

    @GetMapping
    public List<Agence> getall() {
        return agenceService.consulterAgences();

    }
    // 4. GET /agence/ville?ville=Tunis
    @GetMapping("/ville")
    public List<Agence> rechercherParVille(@RequestParam String ville) {
        return agenceService.rechercherAgencesParVille(ville);
    }

    // 7. GET /agence/nom-termine?suffixe=Centre
    @GetMapping("/nom-termine")
    public List<Agence> rechercherParNomTerminantPar(@RequestParam String suffixe) {
        return agenceService.rechercherAgencesParNomTerminantPar(suffixe);
    }

    @GetMapping("/getById/{idAgence}")
    public Agence getByIdAgence(@PathVariable Long idAgence) {
        return agenceService.consulterAgenceById(idAgence);

    }
    @DeleteMapping("/delete/{idAgence}")
    public void supprimerAgence(@PathVariable Long idAgence) {
        agenceService.supprimerAgenceById(idAgence);
    }



}
