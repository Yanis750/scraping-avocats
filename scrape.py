import json
import asyncio
import re
from playwright.async_api import async_playwright

async def scrape_avocats():
    async with async_playwright() as p:
        # headless=True est obligatoire pour Docker
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        print("Connexion à l'annuaire des avocats de Toulouse...")
        await page.goto("https://www.avocats-toulouse.com/annuaire", wait_until="networkidle")

        # 1. Gestion des Cookies
        try:
            cookie_button = page.get_by_text("ACCEPTER TOUS LES COOKIES")
            await cookie_button.click(timeout=5000)
            await page.wait_for_selector(".cookie-cnf-banner--background", state="hidden")
            print("Bandeau de cookies supprimé.")
        except:
            print("Pas de bandeau de cookies détecté.")

        results = []
        page_num = 1
        
        while True:
            # Attente du chargement des fiches
            await page.wait_for_selector("article", timeout=10000)
            avocats = await page.query_selector_all("article")
            
            print(f"Page {page_num} en cours d'extraction...")

            for avocat in avocats:
                # Récupération du bloc de texte complet
                texte_bloc = await avocat.inner_text()
                
                # Extraction du nom complet (Titre de l'article)
                nom_elem = await avocat.query_selector("h2, h3, .field--name-title")
                nom_complet = await nom_elem.inner_text() if nom_elem else ""
                nom_complet = nom_complet.strip()

                # Filtre : On ignore les blocs de recherche ou vides ---
                if not nom_complet or "Rechercher" in nom_complet or "un avocat" in nom_complet.lower():
                    continue

                # Extraction du téléphone par Regex (cherche les formats 05 ou 06)
                tels = re.findall(r'0[1-9](?:[\s.]?\d{2}){4}', texte_bloc)
                telephone = " / ".join(tels) if tels else "Non renseigné"

                # Extraction de l'email par Regex
                emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', texte_bloc)
                email = emails[0] if emails else "Non renseigné"

                # Séparation Nom / Prénom avec comme premier mot = Nom
                parts = nom_complet.split(' ', 1)
                nom = parts[0]
                prenom = parts[1] if len(parts) > 1 else ""

                results.append({
                    "nom": nom,
                    "prenom": prenom,
                    "telephone": telephone,
                    "email": email
                })

            # Gestion de la pagination
            next_button = await page.query_selector("li.next a")
            if next_button:
                page_num += 1
                await next_button.click()
                await page.wait_for_load_state("networkidle")
                await asyncio.sleep(1) # Sécurité stabilité
            else:
                print("Fin de l'annuaire atteinte.")
                break

        # Sauvegarde en JSON
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=4)

        print(f"SUCCÈS : {len(results)} avocats enregistrés dans data.json")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(scrape_avocats())