# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 07:48:30 2025

@author: Dayane Hermam
"""

import pandas as pd
#%%
#
#  Carregando arquivos que precisam de uma lista para subir
#

empresa_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Empresas0.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['cnpj_basico','razao_social','natureza','quali','capital_social', 'porte', 'ente_fed_resp'])

estab_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Estabelecimentos0.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['cnpj_basico','cnpj_ordem','cnpj_dv','id_matriz_filial','nome_fantasia','sit_cadastral','data_sit_cadastral','motivo_sit_cadastral',
                                 'nome_cid_exterior','pais','data_inicio_atividade','cnae_fiscal_princ','cnae_fiscal_sec','tipo_logradouro','logradouro','numero','compl',
                                 'bairro','cep','uf','municipio','ddd_1','telefone_1','ddd_2','telefone_2','ddd_fax','numero_fax','email','sit_especial','data_sit_especial'])

socios_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Socios0.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['cnpj_basico','id_socio','nome_socio_raz_social','doc_socio','quali_socio','data_entrada_sociedade','pais','representante_legal',
                                 'nome_repr','quali_repr_legal','faixa_etaria'])
#%%
empresa_list.head()
estab_list.head()
socios_list.head()

#%%
#
#  Carregando arquivos únicos
#
motivos_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Motivos.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['codigo','descricao'])

municipios_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Municipios.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['codigo','descricao'])

naturezas_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Naturezas.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['codigo','descricao'])

paises_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Paises.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';',
                          names=['codigo','descricao'])

quali_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Qualificacoes.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['codigo','descricao'])

simples_list = pd.read_table("https://arquivos.receitafederal.gov.br/dados/cnpj/dados_abertos_cnpj/2025-10/Simples.zip", 
                          compression='zip', encoding='cp860', quotechar='"', quoting=1, sep=';', 
                          names=['codigo','descricao'])

#%%

motivos_list.head()
municipios_list.head()
naturezas_list.head()
paises_list.head()
quali_list.head()
quali_list.head()

#%%

estab_list.describe()
#%%
empresa_list.to_csv("Empresas.csv")
estab_list.to_csv("Estabelecimentos.csv")
socios_list.to_csv("Sócios.csv")
motivos_list.to_csv("Motivos.csv")
municipios_list.to_csv("Municípios.csv")
naturezas_list.to_csv("Naturezas.csv")
paises_list.to_csv("Países.csv")
quali_list.to_csv("Qaulificações.csv")
simples_list.to_csv("Simples.csv")


 #%%

all_cnpj = pd.merge(empresa_list, estab_list, on="cnpj_basico", how="left", sort=False)

#%%
all_cnpj = pd.merge(all_cnpj, socios_list, on="cnpj_basico", how="left", sort=False)

#%%
all_cnpj.to_csv("CNPJ Completo.csv")
















