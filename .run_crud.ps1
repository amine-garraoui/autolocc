$ErrorActionPreference = 'Stop'
$base = 'http://localhost:8080'
$results = [System.Collections.Generic.List[object]]::new()
$ids = @{}
function CallApi($entity,$method,$path,$body) {
  $uri = "$base/$path"
  try {
    if ($null -ne $body) { $response = Invoke-WebRequest -Uri $uri -Method $method -ContentType 'application/json' -Body ($body | ConvertTo-Json -Depth 8 -Compress) }
    else { $response = Invoke-WebRequest -Uri $uri -Method $method }
    $parsed = $null
    if ($response.Content) { $parsed = $response.Content | ConvertFrom-Json }
    $results.Add([pscustomobject]@{entity=$entity; method=$method; path="/$path"; status=[int]$response.StatusCode; passed=($response.StatusCode -ge 200 -and $response.StatusCode -lt 300); body=$parsed})
    return $parsed
  } catch {
    $code = if ($_.Exception.Response) { [int]$_.Exception.Response.StatusCode } else { 0 }
    $detail = $_.ErrorDetails.Message
    $results.Add([pscustomobject]@{entity=$entity; method=$method; path="/$path"; status=$code; passed=$false; error=if($detail){$detail}else{$_.Exception.Message}})
    throw
  }
}
$specs = @(
  @{name='Agence'; path='agence'; key='idAgence'; create=@{nom='Agence Test Postman';ville='Tunis';adresse='10 rue des Tests';telephone='20000001'}; update=@{nom='Agence Test Modifiee';ville='Ariana';adresse='12 rue des Tests';telephone='20000002'}},
  @{name='Client'; path='client'; key='idClient'; create=@{nom='Test';prenom='Postman';email='postman.autoloc@example.test';telephone='20000003';numPermis='TEST-0003';dateInscription='2026-10-23'}; update=@{nom='Test Modifie';prenom='Postman';email='postman.autoloc@example.test';telephone='20000004';numPermis='TEST-0003';dateInscription='2026-10-23'}},
  @{name='Employe'; path='employe'; key='idEmploye'; create=@{nom='Employe Test';prenom='Postman';role='AGENT';agence=@{idAgence='@agence'}}; update=@{nom='Employe Modifie';prenom='Postman';role='MANAGER';agence=@{idAgence='@agence'}}},
  @{name='Equipement'; path='equipement'; key='idEquipement'; create=@{libelle='GPS Test Postman'}; update=@{libelle='GPS Test Modifie'}},
  @{name='Vehicule'; path='vehicule'; key='idVehicule'; create=@{immatriculation='TST-001';marque='Toyota';modele='Yaris';categorie='CITADINE';tarifJournalier=120.50;statut='DISPONIBLE';agence=@{idAgence='@agence'}}; update=@{immatriculation='TST-001';marque='Toyota';modele='Yaris Modifiee';categorie='CITADINE';tarifJournalier=125.00;statut='DISPONIBLE';agence=@{idAgence='@agence'}}},
  @{name='Maintenance'; path='maintenance'; key='idMaintenance'; create=@{dateDebut='2026-10-23';dateFin='2026-10-24';description='Maintenance test Postman';vehicule=@{idVehicule='@vehicule'}}; update=@{dateDebut='2026-10-23';dateFin='2026-10-25';description='Maintenance test modifiee';vehicule=@{idVehicule='@vehicule'}}},
  @{name='Reservation'; path='reservation'; key='idReservation'; create=@{dateDebut='2026-10-25';dateFin='2026-10-27';statut='EN_ATTENTE';client=@{idClient='@client'};vehicule=@{idVehicule='@vehicule'}}; update=@{dateDebut='2026-10-25';dateFin='2026-10-28';statut='CONFIRMEE';client=@{idClient='@client'};vehicule=@{idVehicule='@vehicule'}}},
  @{name='Contrat'; path='contrat'; key='idContrat'; create=@{dateSignature='2026-10-23';montantTotal=250.00;valide=$true;reservation=@{idReservation='@reservation'}}; update=@{dateSignature='2026-10-23';montantTotal=275.00;valide=$true;reservation=@{idReservation='@reservation'}}},
  @{name='Paiement'; path='paiement'; key='idPaiement'; create=@{montant=125.00;datePaiement='2026-10-23';modePaiement='CARTE';contrat=@{idContrat='@contrat'}}; update=@{montant=140.00;datePaiement='2026-10-23';modePaiement='VIREMENT';contrat=@{idContrat='@contrat'}}}
)
function Resolve-Refs($value) {
  if ($value -is [System.Collections.IDictionary]) { foreach($k in @($value.Keys)){ $value[$k]=Resolve-Refs $value[$k] }; return $value }
  if ($value -is [array]) { return ,@($value | ForEach-Object { Resolve-Refs $_ }) }
  if ($value -is [string] -and $value.StartsWith('@')) { return [long]$ids[$value.Substring(1)] }
  return $value
}
foreach($s in $specs) {
  $created=CallApi $s.name POST $s.path (Resolve-Refs $s.create)
  $id=$created.($s.key)
  if(-not $id){throw "POST $($s.name): identifiant absent"}
  $ids[$s.name.ToLower()]=$id
  [void](CallApi $s.name GET $s.path $null)
  [void](CallApi $s.name GET "$($s.path)/getById/$id" $null)
  $s.update[$s.key]=$id
  $updated=CallApi $s.name PUT $s.path (Resolve-Refs $s.update)
  if($updated.($s.key) -ne $id){throw "PUT $($s.name): id incorrect"}
}
foreach($s in @($specs | Select-Object -Reverse)) {
  [void](CallApi $s.name DELETE "$($s.path)/delete/$($ids[$s.name.ToLower()])" $null)
}
New-Item -ItemType Directory -Force postman | Out-Null
$results | ConvertTo-Json -Depth 12 | Set-Content -Encoding UTF8 postman\resultats-crud.json
$results | Select-Object entity,method,status,passed | Format-Table -AutoSize
if (($results | Where-Object { -not $_.passed }).Count -gt 0) { exit 1 }


