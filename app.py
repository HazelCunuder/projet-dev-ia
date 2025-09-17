import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

## Ventes par Région
figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

## Ventes par Produit
figure1 = px.pie(données, values='qte', names='produit', title='quantité vendue par produit')

## Chiffre d'affaire par produit

données['CA'] = données['prix'] * données ['qte']

figure2 = px.pie(données, values='CA', names='produit', title='CA par produit')

figure.write_html('ventes-par-region.html')
figure1.write_html('ventes-par-produit.html')
figure2.write_html('ca-par-produit.html')

print('pages html générées avec succès !')