"""
=============================================================
  AI Ethics Constitution — Setup & Push Script
  Autore: Davide Carrieri / TaskToolsHub
=============================================================
Questo script:
  1. Estrae i 2 zip (DE + EN) dal Desktop
  2. Copia i JSON nelle cartelle de/ e en/
  3. Inizializza la repository git
  4. Crea la repository su GitHub (TaskToolsHub) via API
  5. Pusha tutto su GitHub via SSH

PREREQUISITI:
  - GitHub Personal Access Token (PAT) con permessi:
      repo, write:org (per creare repo nell'org)
  - SSH key già registrata su GitHub (id_ed25519)
  - Python 3.x
  - git installato

COME OTTENERE IL TOKEN:
  1. GitHub → Settings → Developer Settings
  2. Personal Access Tokens → Tokens (classic)
  3. Generate new token → seleziona: repo, write:org
  4. Copia il token e incollalo qui sotto
=============================================================
"""

import os
import sys
import zipfile
import shutil
import subprocess
import json
import urllib.request
import urllib.error

# ============================================================
# ⚙️ CONFIGURAZIONE — Modifica questi valori
# ============================================================
GITHUB_TOKEN = ""   # <-- INCOLLA QUI IL TUO PERSONAL ACCESS TOKEN
GITHUB_ORG   = "TaskToolsHub"
REPO_NAME    = "ai-ethics-constitution"
REPO_DESC    = "Open-source ethical constitution for local AI models & agents — Anti-Corruption · Privacy · Transparency"
REPO_PUBLIC  = True  # False = privata

DESKTOP      = r"C:\Users\Davide\Desktop"
REPO_DIR     = r"C:\Users\Davide\.antigravity\ai-ethics-constitution"

ZIP_DE_PATTERN = "Open Parser de"
ZIP_EN_PATTERN = "Open Parser en"
# ============================================================

def log(msg, emoji="✅"):
    print(f"{emoji} {msg}")

def find_zip(pattern):
    for f in os.listdir(DESKTOP):
        if pattern.lower() in f.lower() and f.endswith(".zip"):
            return os.path.join(DESKTOP, f)
    return None

def extract_json_from_zip(zip_path, dest_folder):
    os.makedirs(dest_folder, exist_ok=True)
    with zipfile.ZipFile(zip_path, 'r') as z:
        members = z.namelist()
        log(f"  Contenuto zip: {members}", "📦")
        for member in members:
            if member.endswith(".json"):
                # Estrai e rinomina
                data = z.read(member)
                # Determina nome file di destinazione
                basename = os.path.basename(member)
                dest_file = os.path.join(dest_folder, basename)
                with open(dest_file, 'wb') as f:
                    f.write(data)
                log(f"  Estratto: {dest_file}", "📄")
                return dest_file
    return None

def run_git(args, cwd):
    result = subprocess.run(
        ["git"] + args,
        cwd=cwd,
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print(f"  ⚠️  git {' '.join(args)}: {result.stderr.strip()}")
    else:
        print(f"  → git {' '.join(args)}: {result.stdout.strip() or 'OK'}")
    return result.returncode == 0

def create_github_repo():
    if not GITHUB_TOKEN:
        log("Token GitHub mancante! Imposta GITHUB_TOKEN nello script.", "❌")
        return False

    url = f"https://api.github.com/orgs/{GITHUB_ORG}/repos"
    payload = json.dumps({
        "name": REPO_NAME,
        "description": REPO_DESC,
        "private": not REPO_PUBLIC,
        "has_issues": True,
        "has_projects": False,
        "has_wiki": False,
        "auto_init": False
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Authorization": f"token {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "TaskToolsHub-Setup"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            log(f"Repository creata: {data['html_url']}", "🎉")
            return data["ssh_url"]
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        error_data = json.loads(body)
        if "already exists" in body or error_data.get("errors", [{}])[0].get("message", "") == "name already exists on this account":
            log(f"Repository già esistente — uso quella esistente.", "⚠️")
            return f"git@github.com:{GITHUB_ORG}/{REPO_NAME}.git"
        log(f"Errore API GitHub: {e.code} — {body}", "❌")
        return False

def main():
    print("\n" + "="*60)
    print("  🛡️  AI Ethics Constitution — Setup & Push")
    print("="*60 + "\n")

    # 1. Trova i zip
    log("Cerco i file ZIP sul Desktop...", "🔍")
    zip_de = find_zip(ZIP_DE_PATTERN)
    zip_en = find_zip(ZIP_EN_PATTERN)

    if not zip_de:
        log(f"ZIP tedesco non trovato! Cerca file con '{ZIP_DE_PATTERN}' nel Desktop.", "❌")
        sys.exit(1)
    if not zip_en:
        log(f"ZIP inglese non trovato! Cerca file con '{ZIP_EN_PATTERN}' nel Desktop.", "❌")
        sys.exit(1)

    log(f"Trovato DE: {zip_de}")
    log(f"Trovato EN: {zip_en}")

    # 2. Estrai i JSON
    log("\nEstraggo i file JSON...", "📦")
    de_folder = os.path.join(REPO_DIR, "de")
    en_folder = os.path.join(REPO_DIR, "en")

    json_de = extract_json_from_zip(zip_de, de_folder)
    json_en = extract_json_from_zip(zip_en, en_folder)

    if not json_de or not json_en:
        log("Non trovo file JSON nei ZIP. Verifica il contenuto degli archivi.", "❌")
        sys.exit(1)

    # Rinomina in nomi standard
    final_de = os.path.join(de_folder, "open_parser_de.json")
    final_en = os.path.join(en_folder, "open_parser_en.json")
    if json_de != final_de:
        shutil.move(json_de, final_de)
    if json_en != final_en:
        shutil.move(json_en, final_en)

    log(f"File DE: {final_de}")
    log(f"File EN: {final_en}")

    # 3. Inizializza git
    log("\nInizializzo la repository git...", "🔧")
    git_dir = os.path.join(REPO_DIR, ".git")
    if not os.path.exists(git_dir):
        run_git(["init", "-b", "main"], REPO_DIR)
    
    run_git(["config", "user.name", "Davide Carrieri"], REPO_DIR)
    run_git(["config", "user.email", "dcarrieri73@gmail.com"], REPO_DIR)

    # 4. Crea repo su GitHub
    log("\nCreo la repository su GitHub...", "🐙")
    ssh_url = create_github_repo()
    if not ssh_url:
        log("Impossibile creare/trovare la repository GitHub.", "❌")
        sys.exit(1)

    # 5. Aggiungi remote e pusha
    log("\nConfiguro il remote e pusho...", "🚀")
    
    # Rimuovi remote se già esiste
    run_git(["remote", "remove", "origin"], REPO_DIR)
    run_git(["remote", "add", "origin", ssh_url], REPO_DIR)
    run_git(["add", "."], REPO_DIR)
    run_git(["commit", "-m", "feat: initial release — AI Ethics Constitution v1.3.1 (DE + EN)"], REPO_DIR)
    run_git(["push", "-u", "origin", "main"], REPO_DIR)

    print("\n" + "="*60)
    log(f"COMPLETATO! Visita: https://github.com/{GITHUB_ORG}/{REPO_NAME}", "🎉")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
