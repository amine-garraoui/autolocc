package tn.esprit.autoloc.autolocapi.controllers;

import lombok.AllArgsConstructor;
import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.web.bind.annotation.*;
import tn.esprit.autoloc.autolocapi.domain.Reservation;
import tn.esprit.autoloc.autolocapi.service.IReservationService;

import java.time.LocalDate;
import java.util.List;

@RestController
@AllArgsConstructor
@RequestMapping("reservation")
public class ReservationController {
    private final IReservationService reservationService;

    @PostMapping
    public Reservation ajouterReservation(@RequestBody Reservation reservation) {
        return reservationService.ajouterReservation(reservation);
    }

    @PutMapping
    public Reservation modifierReservation(@RequestBody Reservation reservation) {
        return reservationService.modifierReservation(reservation);
    }

    @GetMapping
    public List<Reservation> getall() {
        return reservationService.consulterReservations();

    }
    // 14. GET /reservation/debut-apres?date=2026-01-01
    @GetMapping("/debut-apres")
    public List<Reservation> rechercherDebutApres(
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate date) {
        return reservationService.rechercherReservationsDebutApres(date);
    }

    // 15. GET /reservation/fin-avant?date=2026-12-31
    @GetMapping("/fin-avant")
    public List<Reservation> rechercherFinAvant(
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate date) {
        return reservationService.rechercherReservationsFinAvant(date);
    }

    @GetMapping("/getById/{idReservation}")
    public Reservation getByIdReservation(@PathVariable Long idReservation) {
        return reservationService.consulterReservationById(idReservation);

    }
    @DeleteMapping("/delete/{idReservation}")
    public void supprimerReservation(@PathVariable Long idReservation) {
        reservationService.supprimerReservationById(idReservation);
    }



}
