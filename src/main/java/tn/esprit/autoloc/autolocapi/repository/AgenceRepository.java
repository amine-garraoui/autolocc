package tn.esprit.autoloc.autolocapi.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tn.esprit.autoloc.autolocapi.domain.Agence;

import java.util.List;

public interface AgenceRepository extends JpaRepository<Agence, Long> {

    // 4. Agences situees dans une ville donnee
    List<Agence> findByVille(String ville);

    // 7. Agences dont le nom se termine par une chaine (keyword : EndingWith -> LIKE %x)
    List<Agence> findByNomEndingWith(String suffixe);
}
