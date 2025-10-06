# hytool_streamlit.py
import streamlit as st
import os
import tempfile
import numpy as np
import matplotlib.pyplot as plt
from hytoolpy.tools.load import load
from hytoolpy.tools.diagnostic import diagnostic
from hytoolpy.tools.fitting import fit
from hytoolpy.tools.trial import trial,trial2
from hytoolpy.models import ths, jcb, grf, pcc, pcw, aga, blt, htj, thn, thc, war, warc
import importlib

st.set_page_config(page_title="HyToolPy Plugin", layout="wide")

st.title("💧 HyToolPy Pumping Test Analysis")

# --- 1. Chargement du fichier ---
file = st.file_uploader("📂 Charger un fichier txt, csv ou excel", type=['txt','csv','xlsx','xls'])

if file is not None:
    # Créer un fichier temporaire
    suffix = os.path.splitext(file.name)[1]  # garder la bonne extension (.txt, .csv, etc.)
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(file.read())   # écrire le contenu uploadé
        tmp_path = tmp_file.name      # récupérer le chemin du fichier temporaire

    t, s = load(tmp_path)

    st.success(f"✅ Données chargées : {len(t)} points")
    st.write("Aperçu des premières valeurs :")
    st.write({"t": t[:5], "s": s[:5]})

    # Nettoyer le fichier temporaire si tu veux
    os.remove(tmp_path)

    # --- 2. Diagnostic ---
    st.subheader("📈 Diagnostic plot")
    method = st.radio("Méthode dérivée", options=['Spline', 'Direct', 'Bourdet'], index=0)
    method_map = {'Spline':'s', 'Direct':'d', 'Bourdet':'b'}
    npoints = st.slider("Nombre de points dérivée", 7, 50, 20)
    npoints_bourdet = st.slider("Nombre de points pour Bourdet",1,7,3)

    if st.button("Afficher diagnostic"):
        if method =="Spline":
            fig = diagnostic(t, s, d=npoints, m=method_map[method])  # tracer dessus
        elif method =="Bourdet":
            fig = diagnostic(t, s, d=npoints_bourdet, m=method_map[method])
        elif method =="Direct":
            fig = diagnostic(t, s, m=method_map[method])
            
        # Stocker la figure dans session_state
        st.session_state.fig = fig

    # Afficher la figure si elle existe dans session_state
    if "fig" in st.session_state:
        st.pyplot(st.session_state.fig, use_container_width=True)
    

    # --- 3. Choix du modèle ---
    st.divider()
    st.subheader("⚙️ Choix du modèle")
    model_names = ['ths','jcb','grf','pcc','pcw','aga','blt','htj','thn','thc','war','warc']
    model_name = st.selectbox("Sélection du modèle", model_names)
    model_module = importlib.import_module(f"hytoolpy.models.{model_name}")

    # Paramètres supplémentaires si nécessaire
    extra_params = []
    if model_name == 'aga':
        st.markdown("**Paramètres supplémentaires requis :** rw, rc, r, q")
        rw = st.number_input("Rayon du puits rw [m]", value=0.1, step=0.01)
        rc = st.number_input("Rayon du tubage rc [m]", value=0.05, step=0.01)
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        extra_params = [rw, rc, r, q]
        model_module.pre(*extra_params)
    elif model_name == 'ths':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'warc':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'war':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'thn':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'blt':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'pcw':
        st.markdown("**Paramètres supplémentaires requis :** rw, rc, q, r")
        rw = st.number_input("Rayon du puits rw [m]", value=0.1, step=0.01)
        rc = st.number_input("Rayon du tubage rc [m]", value=0.05, step=0.01)
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r,rw,rc]
    elif model_name == 'blt':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'htj':
        st.markdown("**Paramètres supplémentaires requis :** q, r,e")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        e = st.number_input("Epaisseur aquitard [m]", value=10.0, step=0.1)
        extra_params = [q, r,e]
    elif model_name == 'blt':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
    elif model_name == 'jcb':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'thc':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
    elif model_name == 'blt':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        extra_params = [q, r]
    elif model_name == 'grf':
        st.markdown("**Paramètres supplémentaires requis :** q, r")
        rw = st.number_input("Rayon du puits rw [m]", value=0.1, step=0.01)
        rc = st.number_input("Rayon du tubage rc [m]", value=0.05, step=0.01)
        r = st.number_input("Distance à l'observation r [m]", value=10.0, step=0.1)
        q = st.number_input("Débit Q [m³/s]", value=0.001, step=1e-4, format="%.5f")
        extra_params = [rw, rc, r, q]
        model_module.pre(*extra_params)

    st.session_state.extra_params = extra_params
    
    # --- 4. Fit automatique + sliders ---
    st.subheader("⚡ Fit automatique")

    # Initialisation des variables dans session_state
    if 'fit_done' not in st.session_state:
        st.session_state.fit_done = False
    if 'res' not in st.session_state:
        st.session_state.res = None
    if 'adjusted_params' not in st.session_state:
        st.session_state.adjusted_params = None

    # Bouton pour lancer le fit
    if st.button("Lancer le fit") or st.session_state.fit_done:
        if not st.session_state.fit_done:
            # Calcul du fit
            p0 = model_module.gss(t, s)
            st.write("Paramètres initiaux :", p0)

            # Fit retourne p, stats
            p, stats = fit(p0, t, s, model_name)

            # Stockage en session
            st.session_state.res = {
                "params": p,         # vecteur des paramètres
                "stats": stats       # dict contenant r2, rmse, p_std...
            }
            st.session_state.fit_done = True
            st.session_state.adjusted_params = p.copy()

        res = st.session_state.res
        st.write("Résultats du fit :")
        st.json({
            "params": res["params"].tolist(),
            "p_std": res["stats"]["p_std"].tolist(),
            "r2": res["stats"]["r2"],
            "rmse": res["stats"]["rmse"]
        })

        # --- Visualisation du fit ---
        st.write("📊 Visualisation du fit")
        fig1 = trial2(st.session_state.adjusted_params, t, s, model_name, npoints)
        st.pyplot(fig1)

        # --- Sliders interactifs ---
        st.divider()
        st.subheader("🎛 Ajustement manuel des paramètres")

        # Copie pour ne pas écraser les params du fit
        manual_params = st.session_state.adjusted_params.copy()

        for i, val in enumerate(manual_params):
            manual_params[i] = st.slider(
                f"Paramètre {i+1}", float(val*0.1), float(val*10), float(val)
            )

        # Mettre à jour uniquement le graphe d'ajustement manuel
        fig2 = trial2(manual_params, t, s, model_name, npoints)

        # Calcul des stats pour la version manuelle
        _, stats_manual = fit(manual_params, t, s, model_name)

        # Ajouter R² et RMSE sur le graphique
        import matplotlib.pyplot as plt
        ax = fig2.gca()
        ax.text(0.05, 0.95,
            f"R² = {stats_manual['r2']:.4f}\nRMSE = {stats_manual['rmse']:.4f}",
            transform=ax.transAxes,
            fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle="round", fc="w"))

        st.pyplot(fig2)

            
    # --- 5. Rapport ---

    st.subheader("📝 Rapport")

    # Sélection du nombre de points pour la dérivée
    n_point_rpt = st.slider("Nombre de points dérivée pour Rapport", 7, 50, 20)

    if st.button("Générer le rapport"):
        if st.session_state.fit_done and st.session_state.res is not None:
            res = st.session_state.res
            params = res["params"]
            stats = res["stats"]

            
            if 'extra_params' in st.session_state:
                d = st.session_state.extra_params  # tuple (q, r, e)
            else:
                st.warning("⚠️ Les paramètres supplémentaires (q, r, e) ne sont pas définis.")
                st.stop()

            # Nom et chemin du fichier temporaire
            rpt_filename = f"{model_name}_report.pdf"
            rpt_path = os.path.join(tempfile.gettempdir(), rpt_filename)

            try:
                if hasattr(model_module, "rpt"):
                    # Appel correct du rpt
                    fig, ax = model_module.rpt(
                        p=params,
                        stats=stats,
                        t=t,
                        s=s,
                        d=d,
                        npoint=n_point_rpt,
                        name=model_name.upper(),
                        title=f"{model_name.upper()} model report",
                        author="HyToolPy Streamlit",
                        report="Hydraulic test report",
                        filetype="pdf"
                    )

                    # Sauvegarde propre dans le dossier temporaire
                    fig.savefig(rpt_path, bbox_inches="tight")

                    st.success(f"✅ Rapport généré : {rpt_filename}")

                    # Affichage direct dans Streamlit
                    st.pyplot(fig)

                    # Bouton de téléchargement
                    with open(rpt_path, "rb") as f:
                        st.download_button(
                            label="📥 Télécharger le rapport PDF",
                            data=f,
                            file_name=rpt_filename,
                            mime="application/pdf"
                        )

                else:
                    st.error(f"❌ Le modèle {model_name} ne possède pas encore de fonction rpt().")

            except Exception as e:
                st.error(f"❌ Erreur lors de la génération du rapport : {e}")

        else:
            st.warning("⚠️ Lance d'abord le fit avant de générer le rapport.")


