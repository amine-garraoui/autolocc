# AutoLoc API

API Spring Boot de gestion de location de voitures. Ce projet requiert Java 17 ou plus ; Maven est telecharge automatiquement par le Maven Wrapper lors du premier lancement.

## Mainteneur et adaptation locale

**Mainteneur local : Mohamed Amin**

Cette copie a ete adaptee pour le developpement sur Windows : profil H2 pour le demarrage sans base externe, profil MySQL/MariaDB pour XAMPP, scripts PowerShell de demarrage et cache Maven dans `target/maven-repository`. Les identifiants MySQL sont configurables via `DB_URL`, `DB_USERNAME` et `DB_PASSWORD`.

Les metadonnees d'origine des documents source sont conservees pour ne pas modifier leur attribution historique.

## Demarrage rapide sur Windows

1. Ouvrir PowerShell dans ce dossier.
2. Lancer `.\run-local.ps1`. Si l'execution des scripts est bloquee, utiliser `powershell -ExecutionPolicy Bypass -File .\run-local.ps1`.
3. Attendre le message `Started AutolocApiApplication`, puis ouvrir <http://localhost:8081/swagger-ui/index.html>.
4. Arreter le serveur avec Ctrl+C.

Le profil `local` utilise une base H2 en memoire. Les donnees sont effacees a l'arret. Ce mode ne demande pas d'installer MySQL.

## Utiliser MySQL

Sans profil `local`, l'application se connecte par defaut a `localhost:3306`, base `autoloc_db`, utilisateur `root`. Ces valeurs sont configurables par les variables `DB_URL`, `DB_USERNAME` et `DB_PASSWORD`. Exemple PowerShell :

```powershell
$env:DB_URL = 'jdbc:mysql://localhost:3306/autoloc_db?createDatabaseIfNotExist=true'
$env:DB_USERNAME = 'root'
$env:DB_PASSWORD = 'votre_mot_de_passe'
.\mvnw.cmd spring-boot:run
```

Le compte et le serveur MySQL doivent deja exister. Le profil XAMPP utilise par defaut la base isolee `autoloc_keyword_test` afin de ne pas reutiliser un ancien schema incompatible. Ne stockez pas de vrai mot de passe dans Git.

## Utiliser XAMPP et Postman

1. Demarrer **MySQL** dans XAMPP Control Panel. Le script utilise le port `3306` et cree la base isolee `autoloc_keyword_test`, sans modifier `autoloc_db`. Pour un autre port, utiliser `.\run-xampp.ps1 -DbPort 3307`.
2. Lancer `.\run-xampp.ps1` dans PowerShell. Le serveur API ecoute sur le port `8081`, car le port `8080` est deja utilise par Tomcat. Les identifiants par defaut sont `root` sans mot de passe ; pour les modifier, definir `DB_USERNAME`, `DB_PASSWORD` et eventuellement `DB_URL`.
3. Dans Postman, importer `postman/Atelier-Keyword-Scenario-01.postman_collection.json` et `postman/AutoLoc-XAMPP.postman_environment.json`, puis selectionner **AutoLoc - XAMPP local**.
4. Lancer **Atelier Keywords - Scenario 01**. La collection cree une Toyota de test, verifie la recherche par marque, puis supprime le vehicule de test.

Le profil H2 du demarrage rapide reste disponible pour les essais en memoire.
