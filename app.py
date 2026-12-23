
import streamlit as st
import json
from datetime import datetime

# ==========================================
# SKEW AI MANAGER PRO
# Développé pour SKEW DIGITAL
# ==========================================

st.set_page_config(
    page_title="SKEW AI MANAGER PRO",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# STYLE PROFESSIONNEL
st.markdown("""
<style>
.stApp {
    background: #0b1220;
    color: white;
}
[data-testid="stSidebar"] {
    background: #111c30;
}
h1, h2, h3 {
    color: #55aaff;
}
.stButton button {
    background: #1677e8;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
}
.stButton button:hover {
    background: #0756b5;
    color: white;
}
div[data-testid="stMetric"] {
    background: #14243b;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# MÉMOIRE DE SESSION
if "products" not in st.session_state:
    st.session_state.products = []

if "contents" not in st.session_state:
    st.session_state.contents = []

if "courses" not in st.session_state:
    st.session_state.courses = []

if "ebooks" not in st.session_state:
    st.session_state.ebooks = []

# EN-TÊTE
st.sidebar.markdown("# 🚀 SKEW AI")
st.sidebar.caption("MANAGER PRO")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Tableau de bord",
        "Créateur de contenus",
        "Créateur de formations",
        "Créateur d'ebooks",
        "Publicité marketing",
        "Gestion des produits",
        "Exporter mes données",
        "À propos"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("SKEW DIGITAL © 2026")

# ==========================================
# TABLEAU DE BORD
# ==========================================

if menu == "Tableau de bord":

    st.title("🚀 SKEW AI MANAGER PRO")
    st.subheader("Votre espace intelligent de gestion digitale")

    st.success("Bienvenue dans votre espace SKEW DIGITAL !")

    col1, col2, col3 = st.columns(3)

    col1.metric("Produits", len(st.session_state.products))
    col2.metric("Contenus", len(st.session_state.contents))
    col3.metric("Formations", len(st.session_state.courses))

    st.markdown("---")
    st.subheader("Votre centre de commande")

    st.markdown("""
    Bienvenue dans votre assistant professionnel.

    Depuis cet espace, vous pouvez :

    - Créer des contenus pour les réseaux sociaux.
    - Concevoir des formations numériques.
    - Préparer des ebooks professionnels.
    - Rédiger des publicités commerciales.
    - Organiser vos produits numériques.
    """)

    st.info("Conseil : commencez par le créateur de contenus.")

# ==========================================
# CRÉATEUR DE CONTENUS
# ==========================================

elif menu == "Créateur de contenus":

    st.title("✍️ Créateur de contenus")

    sujet = st.text_input(
        "Quel est le sujet de votre publication ?",
        placeholder="Exemple : apprendre le marketing digital"
    )

    reseau = st.selectbox(
        "Plateforme",
        ["Facebook", "TikTok", "Instagram", "WhatsApp", "LinkedIn"]
    )

    ton = st.selectbox(
        "Style de communication",
        ["Professionnel", "Motivant", "Commercial", "Éducatif"]
    )

    if st.button("Générer ma publication"):

        if sujet.strip():

            contenu = f"""
{ton.upper()} | SKEW DIGITAL

🎯 SUJET : {sujet}

Vous souhaitez développer vos compétences et réussir dans le numérique ?

Aujourd'hui, {sujet.lower()} représente une belle opportunité
pour apprendre, progresser et développer vos projets.

Chez SKEW DIGITAL, nous croyons que la connaissance
est un véritable levier de réussite.

📚 Formez-vous.
💡 Développez vos compétences.
🚀 Passez à l'action !

Suivez SKEW DIGITAL pour découvrir davantage de conseils
et de formations.

#SKEWDIGITAL #Formation #Digital #AfriqueFrancophone
            """

            st.session_state.contents.append({
                "date": datetime.now().strftime("%d/%m/%Y"),
                "reseau": reseau,
                "sujet": sujet,
                "contenu": contenu
            })

            st.subheader("Votre publication")
            st.text_area("Résultat", contenu, height=300)

            st.download_button(
                "Télécharger la publication",
                contenu,
                file_name="publication_skew.txt"
            )

        else:
            st.warning("Veuillez saisir un sujet.")

# ==========================================
# CRÉATEUR DE FORMATIONS
# ==========================================

elif menu == "Créateur de formations":

    st.title("🎓 Créateur de formations")

    nom = st.text_input(
        "Titre de la formation",
        placeholder="Exemple : Marketing digital de zéro à intermédiaire"
    )

    niveau = st.selectbox(
        "Niveau",
        ["Débutant", "Intermédiaire", "Avancé"]
    )

    nombre = st.slider(
        "Nombre de modules",
        3, 15, 6
    )

    if st.button("Créer mon programme"):

        if nom.strip():

            themes = [
                "Introduction et fondamentaux",
                "Les notions essentielles",
                "Les outils indispensables",
                "Méthodes et stratégies",
                "Mise en pratique",
                "Techniques avancées",
                "Études de cas",
                "Développement des compétences",
                "Erreurs à éviter",
                "Stratégies professionnelles",
                "Exercices pratiques",
                "Évaluation des connaissances",
                "Projet final",
                "Perspectives professionnelles",
                "Conclusion et plan d'action"
            ]

            programme = f"# {nom}\n\nNiveau : {niveau}\n\n"

            for i in range(nombre):
                programme += (
                    f"## Module {i+1} : {themes[i]}\n\n"
                    f"Objectif : comprendre et maîtriser "
                    f"les notions liées à ce module.\n\n"
                    "Contenu :\n"
                    "- Présentation des concepts.\n"
                    "- Explications détaillées.\n"
                    "- Exemples pratiques.\n"
                    "- Exercices d'application.\n\n"
                )

            st.session_state.courses.append({
                "titre": nom,
                "programme": programme
            })

            st.markdown(programme)

            st.download_button(
                "Télécharger ma formation",
                programme,
                file_name="formation_skew.md"
            )

        else:
            st.warning("Donnez un titre à votre formation.")

# ==========================================
# CRÉATEUR D'EBOOKS
# ==========================================

elif menu == "Créateur d'ebooks":

    st.title("📚 Créateur d'ebooks")

    titre = st.text_input(
        "Titre de votre ebook",
        placeholder="Exemple : Réussir dans le marketing digital"
    )

    public = st.text_input(
        "Public cible",
        placeholder="Exemple : Débutants et entrepreneurs"
    )

    chapitres = st.slider(
        "Nombre de chapitres",
        3, 15, 8
    )

    if st.button("Créer le plan de mon ebook"):

        if titre.strip():

            ebook = f"# {titre}\n\n"
            ebook += f"Public cible : {public}\n\n"
            ebook += "## Introduction\n\n"
            ebook += (
                "Présentation du sujet, des objectifs et "
                "des bénéfices attendus par le lecteur.\n\n"
            )

            for i in range(1, chapitres + 1):

                ebook += (
                    f"## Chapitre {i} : "
                    f"Les fondamentaux du sujet\n\n"
                    "### Objectifs du chapitre\n"
                    "- Comprendre les notions essentielles.\n"
                    "- Identifier les bonnes pratiques.\n\n"
                    "### Explication\n"
                    "Développer les concepts avec des exemples "
                    "et des applications pratiques.\n\n"
                    "### Exercice pratique\n"
                    "Mettre en application les connaissances "
                    "acquises.\n\n"
                )

            ebook += "## Conclusion\n\n"
            ebook += (
                "Récapitulatif des connaissances et "
                "recommandations pour passer à l'action.\n"
            )

            st.session_state.ebooks.append({
                "titre": titre,
                "ebook": ebook
            })

            st.markdown(ebook)

            st.download_button(
                "Télécharger mon ebook",
                ebook,
                file_name="ebook_skew.md"
            )

        else:
            st.warning("Veuillez saisir le titre de votre ebook.")

# ==========================================
# PUBLICITÉ MARKETING
# ==========================================

elif menu == "Publicité marketing":

    st.title("📢 Studio publicitaire")

    entreprise = st.text_input(
        "Nom de l'entreprise"
    )

    produit = st.text_input(
        "Produit ou service à promouvoir"
    )

    avantage = st.text_area(
        "Quel est l'avantage principal ?"
    )

    contact = st.text_input(
        "Contact commercial"
    )

    if st.button("Créer ma publicité"):

        if entreprise.strip() and produit.strip():

            pub = f"""
🔥 {entreprise.upper()}

Vous recherchez {produit} ?

Découvrez une solution qui vous permet de profiter
de nombreux avantages !

⭐ {avantage}

📞 Contact : {contact}

N'attendez plus !
Contactez-nous dès maintenant.

{entreprise} : votre satisfaction, notre priorité !
            """

            st.subheader("Votre publicité")
            st.text_area("Texte publicitaire", pub, height=250)

            st.download_button(
                "Télécharger ma publicité",
                pub,
                file_name="publicite_skew.txt"
            )

        else:
            st.warning("Remplissez le nom de l'entreprise et le produit.")

# ==========================================
# GESTION DES PRODUITS
# ==========================================

elif menu == "Gestion des produits":

    st.title("🛒 Gestion des produits numériques")

    with st.form("produit_form"):

        nom = st.text_input("Nom du produit")
        prix = st.number_input(
            "Prix en FCFA",
            min_value=0,
            step=500
        )

        categorie = st.selectbox(
            "Catégorie",
            ["Ebook", "Formation", "Guide pratique", "Autre"]
        )

        ajouter = st.form_submit_button("Ajouter le produit")

        if ajouter:

            if nom.strip():

                st.session_state.products.append({
                    "nom": nom,
                    "prix": prix,
                    "categorie": categorie
                })

                st.success("Produit ajouté avec succès.")

            else:
                st.warning("Saisissez le nom du produit.")

    st.markdown("---")
    st.subheader("Catalogue des produits")

    if st.session_state.products:

        for i, p in enumerate(st.session_state.products):

            st.markdown(
                f"**{p['nom']}** | "
                f"{p['categorie']} | "
                f"{p['prix']:,.0f} FCFA"
            )

            if st.button("Supprimer", key=f"del_{i}"):
                st.session_state.products.pop(i)
                st.rerun()

    else:
        st.info("Aucun produit enregistré.")

# ==========================================
# EXPORTER LES DONNÉES
# ==========================================

elif menu == "Exporter mes données":

    st.title("💾 Sauvegarde de vos données")

    donnees = {
        "entreprise": "SKEW DIGITAL",
        "date_export": datetime.now().isoformat(),
        "produits": st.session_state.products,
        "contenus": st.session_state.contents,
        "formations": st.session_state.courses,
        "ebooks": st.session_state.ebooks
    }

    fichier = json.dumps(
        donnees,
        ensure_ascii=False,
        indent=4
    )

    st.download_button(
        "Télécharger toutes mes données",
        fichier,
        file_name="sauvegarde_skew.json",
        mime="application/json"
    )

    st.info(
        "Pensez à télécharger régulièrement vos sauvegardes. "
        "Les données en mémoire de session ne constituent pas "
        "un stockage permanent."
    )

# ==========================================
# À PROPOS
# ==========================================

elif menu == "À propos":

    st.title("À propos de SKEW AI MANAGER PRO")

    st.markdown("""
    ## SKEW DIGITAL

    **SKEW AI MANAGER PRO** est un assistant numérique
    conçu pour faciliter la gestion des activités digitales.

    ### Notre mission

    Rendre la création de contenus et la formation
    numérique plus accessibles en Afrique francophone.

    ### Nos domaines

    - Marketing digital
    - Intelligence artificielle
    - Formations numériques
    - Création de contenus
    - Entrepreneuriat digital

    ### Notre vision

    Devenir une référence africaine dans la formation
    et les solutions numériques.

    **SKEW DIGITAL — Apprendre, créer et entreprendre.**
    """)

st.sidebar.markdown("---")
st.sidebar.caption("Version 1.0 | SKEW DIGITAL")
