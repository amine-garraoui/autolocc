package tn.esprit.autoloc.autolocapi.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tn.esprit.autoloc.autolocapi.domain.Maintenance;

import java.time.LocalDate;
import java.util.List;

public interface MaintenanceRepository extends JpaRepository<Maintenance, Long> {

    // 16. Maintenances dont la date de fin est comprise entre deux dates (keyword : Between, bornes incluses)
    List<Maintenance> findByDateFinBetween(LocalDate dateMin, LocalDate dateMax);
}
