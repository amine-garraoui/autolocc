package tn.esprit.autoloc.autolocapi.service;

import tn.esprit.autoloc.autolocapi.domain.Agence;

import java.util.List;

public interface IAgenceService {
    Agence ajouterAgence(Agence agence);
    Agence modifierAgence(Agence agence);
    List<Agence> consulterAgences();
    Agence consulterAgenceById(Long idAgence);
    List<Agence> rechercherAgencesParVille(String ville);
    List<Agence> rechercherAgencesParNomTerminantPar(String suffixe);
    void supprimerAgenceById(Long idAgence);
}
