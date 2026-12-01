package tn.esprit.autoloc.autolocapi.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tn.esprit.autoloc.autolocapi.domain.Reservation;

import java.time.LocalDate;
import java.util.List;

public interface ReservationRepository extends JpaRepository<Reservation, Long> {

    // 14. Reservations dont la date de debut est posterieure a une date (keyword : After -> >)
    List<Reservation> findByDateDebutAfter(LocalDate date);

    // 15. Reservations dont la date de fin est anterieure a une date (keyword : Before -> <)
    List<Reservation> findByDateFinBefore(LocalDate date);
}
