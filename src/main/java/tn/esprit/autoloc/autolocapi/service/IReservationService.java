package tn.esprit.autoloc.autolocapi.service;

import tn.esprit.autoloc.autolocapi.domain.Reservation;

import java.time.LocalDate;
import java.util.List;

public interface IReservationService {
    Reservation ajouterReservation(Reservation reservation);
    Reservation modifierReservation(Reservation reservation);
    List<Reservation> consulterReservations();
    Reservation consulterReservationById(Long idReservation);
    List<Reservation> rechercherReservationsDebutApres(LocalDate date);
    List<Reservation> rechercherReservationsFinAvant(LocalDate date);
    void supprimerReservationById(Long idReservation);
}
