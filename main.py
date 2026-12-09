import requests
import streamlit as st
import pandas as pd
import base64
from pathlib import Path

ASSETS = Path(__file__).parent / "assets"


st.set_page_config(
    page_title="Conversor de Galeão",
    page_icon="🪙",
    layout="centered",
    initial_sidebar_state="expanded"
)
url = "https://economia.awesomeapi.com.br/json/last/GBP-BRL"


def obter_chave():
    try:
        return st.secrets["AWESOMEAPI_KEY"]
    except Exception:
        return None  # sem chave (ex.: rodando local sem secrets.toml)


@st.cache_data(ttl=300, show_spinner=False)
def buscar_cotacao():
    headers = {}
    chave = obter_chave()
    if chave:
        headers["x-api-key"] = chave
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
    return float(r.json()["GBPBRL"]["bid"])


try:
    valor = buscar_cotacao()
except requests.exceptions.RequestException as e:
    st.error(f"Não foi possível conectar à API: {type(e).__name__}: {e}")
    st.stop()

class Dinheiro:
    def __init__(self):
        self.galeao_libras = 5.00
        self.sicle_libras = 0.2941
        self.nuque_libras = 0.01014


    def converter_galeao(self, valor):
        resultado = valor * self.galeao_libras
        return resultado

    def converter_sicle(self, valor):
        resultado = valor * self.sicle_libras 
        return resultado

    def converter_nuque(self, valor):
        resultado =  valor * self.nuque_libras
        return resultado
    
    def valores_galeao(self, valor):
        resultado_reais = valor * self.galeao_libras
        return resultado_reais

    def valores_sicle(self, valor):
        resultado_reais = valor * self.sicle_libras 
        return resultado_reais
    
    def valores_nuque(self, valor):
        resultado_reais = valor * self.nuque_libras
        return resultado_reais


moedas = Dinheiro()







st.title("CONVERSOR DE GALEÕES PARA REAIS", text_alignment="center")

st.divider()






reais = st.number_input("Insira o valor que você deseja converter", min_value=0.0, step=1.0)

moeda = st.selectbox("Selecione a moeda que você deseja converter", ["galeão", "sicle", "nuque" ])

inverter = st.toggle("Reais para galeões")


if inverter:
    if st.button("converter"):
        if moeda == "galeão":
            resultado = reais / (moedas.galeao_libras * valor)
        elif moeda == "sicle":
            resultado = reais / (moedas.sicle_libras * valor)
        elif moeda == "nuque":
            resultado = reais / (moedas.nuque_libras * valor)

        st.metric("Valor convertido", f"{resultado:.2f}")

else:
    if st.button("converter"):
        if moeda == "galeão":
            resultado = valor * moedas.converter_galeao(reais)
        elif moeda == "sicle":
            resultado = valor * moedas.converter_sicle(reais)
        elif moeda == "nuque":
            resultado = valor * moedas.converter_nuque(reais)

        st.metric("Valor convertido", f"R$ {resultado:.2f}")



dados_tabela = {
    "Moeda": ["Galeão", "Sicle", "Nuque"],
    "Cotação atual em reais": [
        moedas.converter_galeao(valor),
        moedas.converter_sicle(valor),
        moedas.converter_nuque(valor)
    ]
}

dt = pd.DataFrame(dados_tabela)

st.dataframe(dt,hide_index=True)


import base64
from io import BytesIO
from urllib.parse import quote

import streamlit as st
from PIL import Image




def carregar_imagem(caminho):
    
    with Image.open(caminho) as original:
        imagem = original.convert("RGBA")
    imagem.thumbnail((56, 56))

    buffer = BytesIO()
    imagem.save(buffer, format="WEBP", quality=80)
    return base64.b64encode(buffer.getvalue()).decode()




@st.cache_data
def gerar_css():
    imagens = "".join(
        f"<image id='{nome}' width='28' height='28' "
        f"href='data:image/webp;base64,{carregar_imagem(ASSETS/f"{nome}.webp")}'/>"
        for nome in ("galeao", "sicle", "nuque")
    )

   
    posicoes = (
        ("galeao", 0, 0), ("nuque", 42, 0), ("sicle", 84, 0),
        ("sicle", 21, 42), ("galeao", 63, 42), ("nuque", 105, 42),
        ("nuque", -21, 42),
    )
    moedas = "".join(
        f"<use href='#{nome}' x='{x}' y='{y}'/>" for nome, x, y in posicoes
    )

    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' width='126' height='84'>"
        f"<defs>{imagens}</defs><g opacity='.12'>{moedas}</g></svg>"
    )
   
    dados = quote(svg, safe="/:;,=+'")

    return (
        "<style>.stApp { background-image: "
        f'url("data:image/svg+xml,{dados}"); }}</style>'
    )


st.markdown(gerar_css(), unsafe_allow_html=True)



with st.expander("Conheça as moedas bruxas", expanded=False):

    st.write("Moeda bruxa é a moeda usada pelo mundo mágico, que consiste em três moedas diferentes. Em ordem decrescente de valor, são elas: Galeão, Sicle e Nuque. Elas são de ouro, prata, e bronze, respectivamente. ")
    st.write("De acordo com Rúbeo Hagrid, há 17 Sicles em um Galeão, e 29 Nuques em um Sicle, ou seja, há 493 Nuques em um Galeão. Em torno da borda de cada moeda há uma série de números que representam um número de série que pertence ao Duende que fundiu a moeda.")
    st.write("O dinheiro em si é pensado para ser uma das cinco exceções à Lei da Transfiguração Elemental de Gamp. O que significa que não pode ser criada a partir do nada. A exceção, a Pedra Filosofal, que pode converter outros metais em ouro, não parece haver nenhum outro método de obtenção. A tentativa de duplicar o dinheiro com o feitiço Geminio também é ineficaz, como duplicatas criadas a partir Geminio são inúteis.")
    st.caption(
    "Fonte: Harry Potter Wiki (Fandom)"
)
    st.markdown(
        "[Consultar fonte](https://harrypotter.fandom.com/pt-br/wiki/Moeda_bruxa)"
    )


with st.expander("Afinal, quanto vale um galeão?", expanded=False):

    st.markdown("""
    Bom, se você é um bruxo inteligente, ou apenas mais um corvino, ressalvas feitas a Gilderoy Lockhart, sabe que não podemos acreditar em qualquer coisa que encontramos na internet. Por isso, reservei esta pequena seção para explicar como desenvolvi a lógica de conversão, com base nas informações que consegui coletar.

    Todos nós sabemos o quão incríveis são os livros de J. K. Rowling. Entretanto, a autora não é economista, e isso fica evidente em algumas inconsistências relacionadas à conversão do dinheiro bruxo para o dinheiro trouxa.

    Mas vamos lá!

    ---

    A informação mais antiga que podemos encontrar sobre o valor aproximado do galeão está em uma entrevista que a própria J.K. Rowling concedeu à Comic Relief, em 2001, e que está disponível para consulta neste link:

    [Entrevista à Comic Relief (2001)](https://web.archive.org/web/20091023035038/http://www.accio-quote.org/articles/2001/0301-comicrelief-staff.htm)

    Nela, a autora é questionada sobre o valor do galeão, ao que responde que seria em torno de cinco libras, embora a taxa de câmbio possa variar.

    > Rebecca Boswell – What is the approximate value of a galleon?
    >
    > About five pounds, though the exchange rate varies!
    >
    > (ROWLING, 2001, tradução minha: aproximadamente cinco libras, embora a taxa de câmbio varie.)

    Essa informação é consistente e está de acordo com os livros que a própria autora escreveu para a caridade, *Fantastic Beasts and Where to Find Them* e *Quidditch Through the Ages*, nos quais encontramos as anotações de Dumbledore. Em uma delas, o personagem declara:

    > Widespread amusement
    > is converted into large amounts of money
    > (over 250 million dollars
    > since they started in 1985 –
    > which is the equivalent
    > of over 174 million pounds
    > or thirty-four million Galleons).
    >
    > (Foreword by Albus Dumbledore)
    >
    > — *Quidditch Through the Ages* (ROWLING, 2001).

    Com esses valores, o galeão ficaria em torno de £5,12 (libras esterlinas).

    Entretanto, isso diverge do próprio preço escrito nas capas dos livros: £4,99 ou 1 Galleon, 11 Sickles e US$ 3,99 ou 14 Sickles, 3 Knuts, para as versões originais do Reino Unido e dos Estados Unidos, respectivamente.

    Essa divergência se mostra palco de discussões antigas até mesmo entre os próprios fãs. Em uma discussão no subreddit r/harrypotter, publicada em 4 de fevereiro de 2016, um usuário afirma que:

    > "Então, vendo isso, comecei a fazer umas contas e cheguei nesses valores aproximados pra grana bruxa:
    >
    > Galeão = ~US$ 25 (dólares)
    >
    > Sickle = ~US$ 1,50 (dólares)
    >
    > Knut = US$ 0,05 (dólares)."
    >
    > (AUBIEISMYHOMIE, 2016, tradução minha).

    O que me parece uma conversão com um valor bastante alto, mas gosto de deixar a menção ao fato de também ser objeto de curiosidade recorrente.

    O post pode ser encontrado neste link:

    [Discussão no Reddit (2016)](https://www.reddit.com/r/harrypotter/comments/43qv9c/lets_talk_wizard_money_a_look_through_everything/)

    E não para por aí. Alguns artigos foram publicados sobre o assunto, mas darei enfoque a um específico.

    Publicado em 19 de julho de 2022, no periódico Oxford Open Economics, o artigo Potterian Economics, de Daniel Levy e Avichai Snir, não se limita a investigar o valor monetário das moedas bruxas: os autores analisam também aspectos mais amplos da economia do universo de Harry Potter.

    Como nosso foco está na conversão monetária, vou me concentrar nessa parte do estudo.

    No artigo, além de citar fontes já anteriormente mencionadas aqui, os autores fazem uma comparação com itens trouxas equivalentes e chegam à seguinte conclusão:

    > "These figures imply that one Galleon is equivalent to £4.95 or $7.30, and one Sickle is equivalent to £0.30 or $0.45."
    >
    > (LEVY; SNIR, 2022).

    E os itens que eles comparam:

    > "For example, Hermione, Ron and Harry pay six Sickles for three butter beers (Rowling, 2003, p. 251), i.e. two Sickles per butter beer. We can reasonably assume that butter beer is not a real beer with significant alcoholic content, because otherwise, it would imply that Harry Potter and his friends, all of them underage wizards, are consuming alcoholic beverages, which is unlikely. In other words, we assume that butter beer is more like Muggles’ root beer or cream soda. In that case, the price of a single bottle of butter beer, two Sickles, which is equivalent to about £0.60 or $0.90, seems reasonable for a price paid by school kids for a soft drink. Hot chocolate on a night bus also costs two Sickles (Rowling, 1999b, p. 22), i.e. £0.60 or $0.90, also reasonable. As another example, Arthur Weasley, the Head the Office for the Detection and Confiscation of Counterfeit Defensive Spells and Protective Objects, is fined 50 Galleons for bewitching a Muggle car (Rowling, 1999a, p. 142), which is equivalent to about $375.00. This is comparable to the monetary fines assessed for various types of traffic violations in the real Muggle world, such as in California (Source: catrafficticket.com/ca-traffic-ticket-fines/, accessed on June 6, 2022.). Other examples include the cost of traveling on a night bus to London, 11 Sickles or about $4.95 (Rowling, 1999b, p. 22), birthday present of 10 Galleons, which is equivalent to about $73 (Rowling, 1999b, p. 36), etc. All these prices seem reasonable (Note: Using the above exchange rate, $7.5/Galleon, CNN has even published the Wizard Calculator, offering conversion services to/from the US dollars to/from the Potterian currency units. Source: money.cnn.com/2001/10/23/saving/wizard_calc/index.htm, accessed on June 6, 2022.).
    >
    > Third, in an interview on March 12, 2001, when asked by Rebecca Boswell, ‘What is the approximate value of a galleon?’ J.K. Rowling’s reply was ‘About five pounds, though the exchange rate varies!’ (Source: https://www.hp-lexicon.org/2007/02/04/wizard-money/, accessed June 6, 2022.) We conclude therefore that the Galleon–Dollar exchange rate is about $7.30/Galleon."
    >
    > (LEVY; SNIR, 2022).

    Caso o assunto tenha despertado seu interesse, deixo aqui o link do artigo completo, disponível para leitura:

    [Potterian Economics — Oxford Open Economics](https://doi.org/10.1093/ooec/odac004)

    Após consultar diversas fontes e considerar essas variações, cheguei à conclusão de que deveria utilizar um valor padrão de 5 pounds, considerando a ideia de que não haja variação econômica nem uma taxa de câmbio.
    """)


with st.expander("Sobre o projeto", expanded=False):
    st.write("O Conversor de Galeões é um projeto independente e fan-made, desenvolvido com fins educacionais e sem qualquer finalidade comercial. Seu objetivo é proporcionar uma experiência divertida e sanar a curiosidade de uma conversão entre as moedas do universo bruxo e o real brasileiro.")
    st.write("Harry Potter, seus personagens, nomes, elementos e demais propriedades intelectuais relacionadas pertencem a J.K. Rowling e aos respectivos detentores de direitos. Este projeto não possui vínculo, patrocínio ou aprovação oficial da autora ou de seus representantes.")
    st.write("Feito por fã, para fãs. ⚯")






st.bottom.caption("⚡ Desenvolvido por vitória riserio ⚡", text_alignment="center")