# Laborator 6 - Recombee: interactiuni si recomandari

**Student:** Bolfă Robert-Ion

## Interactiuni trimise

| Ce                           | Valoare                                      |
| ---------------------------- | -------------------------------------------- |
| Item-uri valide in catalog   | 8807                                         |
| Utilizatori                  | 21 (`user_001` ... `user_020` + `demo_user`) |
| Interactiuni `AddDetailView` | 153                                          |
| Loturi `Batch`               | 2 (100 + 53)                                 |

Vizualizarile fixe ale lui `demo_user`:

| ID  | Titlu                | Tip     | Gen             |
| --- | -------------------- | ------- | --------------- |
| s1  | Dick Johnson Is Dead | Movie   | Documentar      |
| s2  | Blood & Water        | TV Show | Drama / mister  |
| s3  | Ganglands            | TV Show | Crima / actiune |

## Recomandari primite pentru `demo_user`

| #   | ID    | Titlu                  | Tip     | An   | Regizor         |
| --- | ----- | ---------------------- | ------- | ---- | --------------- |
| 1   | s6185 | Arisan 2               | Movie   | 2011 | Nia Dinata      |
| 2   | s98   | Kid Cosmic             | TV Show | 2021 | -               |
| 3   | s8056 | Something's Gotta Give | Movie   | 2003 | Nancy Meyers    |
| 4   | s3450 | Creeped Out            | TV Show | 2019 | -               |
| 5   | s2669 | Earth and Blood        | Movie   | 2020 | Julien Leclercq |

Recomandarile par variate pentru ca interactiunile sunt putine (153 din 8807 filme) si generate aleator, deci Recombee nu are tipare reale de gust din care sa invete.

## Verificare in Recombee Admin UI

Dashboard-ul KPI din baza `upb-robert-lab-dev` arata 153 de vizualizari, 21 de utilizatori activi si 1 cerere de recomandari, adica exact ce a trimis scriptul. CTR-ul este 0% pentru ca niciun utilizator nu a vizualizat un film venit dintr-o recomandare.

![Recombee KPI](recombee_kpi.png)
