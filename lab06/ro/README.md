[← Înapoi la indexul general](../../README.md) | 🇬🇧 English Version TBA

**Acces Rapid:** [📄 Vezi `recombee_interactions.py`](../recombee_interactions_rec.py)

---

# Laborator 6: Sistem de recomandare cu Recombee - interacțiuni și recomandări

În cadrul acestui laborator veți continua lucrul cu platforma **Recombee** și cu catalogul de item-uri încărcat în laboratoarele anterioare, adăugând utilizatori și interacțiuni de tip vizualizare (`AddDetailView`) și rulând un motor de recomandare (`RecommendItemsToUser`).

- **Link API oficial:** [Recombee API Reference](https://docs.recombee.com/api)
- **Limbajul de programare:** La alegere. *Recombee* pune la dispoziție SDK-uri oficiale în următoarele limbaje: JavaScript, Python, Java, Ruby, PHP, C#, Node.js.

## Cerințe preliminare

1. Asigurați-vă că ați finalizat cu succes *Laboratorul 2* (proprietățile sunt definite în Recombee) și *Laboratorul 3* (catalogul de item-uri este încărcat în Recombee).
2. Asigurați-vă că ați configurat mediul virtual Python conform [Ghidului de instalare din rădăcină](../../README.md).
3. Asigurați-vă că aveți instalate pachetele din `requirements.txt`.
4. Dataset-ul vostru (*CSV*) folosit la item-uri se află în folderul de lucru (pentru extragerea ID-urilor valide de item-uri sau pentru a le folosi în generatorul de interacțiuni).

## Cerințe de implementare

### 1. Pregătirea utilizatorilor și a interacțiunilor

- **Utilizatori:** Creați un set de utilizatori (de ex. `user_001` .. `user_020`, inclusiv un utilizator de test dedicat) prin generatorul inclus în script sau dintr-o sursă proprie.
- **Interacțiuni (`AddDetailView`):** Trimiteți interacțiuni de tip vizualizare detalii (`AddDetailView`) între utilizatori și item-uri existente în catalogul vostru (de ex. minimum `100` de interacțiuni în total).
- **Creare automată:** Folosiți `cascade_create=True` (`cascadeCreate=True`) la `AddDetailView` (și/sau `AddUser`), astfel încât utilizatorii să fie creați automat la nevoie.

### 2. Verificare în Recombee Admin UI

1. Intrați în contul vostru pe [Recombee Admin UI](https://admin.recombee.com/).
2. Verificați în secțiunile **Users** și **Interactions** (sau **Items**) că utilizatorii și interacțiunile `DetailView` au fost înregistrate.

### 3. Trimiterea interacțiunilor și rularea recomandărilor

- Folosind API-ul/SDK-ul oficial, implementați un script care trimite interacțiunile `AddDetailView` în loturi (**Batch**) și apoi apelează endpoint-ul **`RecommendItemsToUser`** pentru cel puțin un utilizator.
- **Notă de optimizare:** Folosiți `Batch` pentru trimiterea interacțiunilor, exact ca la încărcarea item-urilor în *Laboratorul 3*.
- **Notă de testare:** Creați un utilizator demonstrativ (de ex. `demo_user`) care a vizualizat câteva item-uri relevante și afișați în consolă recomandările primite de la Recombee (`return_properties=True`).

#### Codul de pornire în *Python* (*boilerplate*)

Dacă veți lucra în *Python*, puteți porni de la script-ul [📄 `recombee_interactions.py`](../recombee_interactions.py).

##### Instalare biblioteci

Înainte de a rula codul, trebuie să instalați cele două biblioteci necesare din terminal:

```bash
pip install recombee-api-client pandas
```

##### Modificare cod

Modificați codul din fișier conform instrucțiunilor din `TODO`-uri, astfel încât să generați/trimiteți interacțiuni `AddDetailView` și să rulați recomandări pentru utilizatori.

### 4. Livrabile obligatorii

- **Repository:** Actualizați repository-ul de *GitHub*/*GitLab* adăugând noul script de interacțiuni și recomandări.
- **Documentație:** Actualizați fișierul `README.md` menționând interacțiunile trimise și exemplul de recomandări obținute.
- **Predare:** Încărcați pe platforma Moodle un fișier cu extensie `.txt` care conține exclusiv link-ul către repository-ul vostru.

## Barem de notare

| Nr. | Criteriu    | Punctaj |
| - | -------- | ------- |
| 1 | Pregătirea corectă a utilizatorilor și a perechilor (`userId`, `itemId`) valide din catalog | 25p |
| 2 | Trimiterea interacțiunilor `AddDetailView` prin `Batch` folosind SDK-ul Recombee | 30p |
| 3 | Rularea și afișarea corectă a recomandărilor (`RecommendItemsToUser`) pentru un utilizator | 25p |
| 4 | Verificarea în Recombee Admin UI și actualizarea documentației (`README.md`) / livrabilului | 20p |
