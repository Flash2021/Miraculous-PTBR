# gera instalador/Miraculous_PTBR.iss (modelo White Day) e LEIAME; copia saida/ para instalador/arquivos
import hashlib,shutil,re,uuid,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
h=lambda p:hashlib.sha1(open(p,"rb").read()).hexdigest()
AA="MiraculousRiseOfTheSphinx_Data\\\\StreamingAssets\\\\aa\\\\StandaloneWindows64\\\\"
BUNS=[("NOTICIA","heavyassets_assets_tex_item_phonenews_00_00.tga.bundle"),      # manchete do celular
      ("PLACA","default_assets_tex_opening_cinematic_props_01.bundle"),         # placa "operação Paris Limpa"
      ("QUADROS","heavyassets_assets_tex_prop_activatorpicture_atlas.png.bundle"),# quadros das fases
      ("FALHA","heavyassets_assets_tex_vfx_cs_sq16_system_failure.png.bundle"),  # "falha no sistema" (Gamer)
      ("POMBO","heavyassets_assets_tex_prop_activatorpicture_00_00.png.bundle"), # cartaz "Sr. Pombo"
      ("GAMEOVER","heavyassets_assets_tex_vfx_cs_sq16_gameover.png.bundle")]      # "fim de jogo" (Gamer)
N=[("TEXTOS","resources.assets","MiraculousRiseOfTheSphinx_Data\\\\","backup/resources.assets")]+[(k,b,AA,"backup/bundles/"+b) for k,b in BUNS]
OUT=[k for k,*_ in N[1:]]
os.makedirs("instalador/arquivos",exist_ok=True)
for _,n,_,_ in N: shutil.copyfile("saida/"+n,"instalador/arquivos/"+n)
# padrão: o .iss já existe -> só atualiza os SHA-1 (original e traduzido) de cada arquivo; --refazer-iss gera tudo do modelo
if os.path.exists("instalador/Miraculous_PTBR.iss") and "--refazer-iss" not in sys.argv:
    q=open("instalador/Miraculous_PTBR.iss",encoding="utf-8-sig").read()
    for k,n,_,b in N:
        q,c1=re.subn(rf"(\n  {k}_SHA = ')[0-9a-f]{{40}}(';)",lambda m:m.group(1)+h(b)+m.group(2),q)
        q,c2=re.subn(rf"(\n  {k}_SHA_PT = ')[0-9a-f]{{40}}(';)",lambda m:m.group(1)+h("saida/"+n)+m.group(2),q)
        assert c1==c2==1,(k,c1,c2)
    open("instalador/Miraculous_PTBR.iss","w",encoding="utf-8-sig",newline="").write(q)
    print("instalador/arquivos e SHA-1 do .iss atualizados ("+str(len(N))+" arquivos)"); raise SystemExit
s=open('../WhiteDay_PTBR/instalador/WhiteDay_PTBR.iss',encoding='utf-8-sig').read()
def t(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
def corta(a,b,novo=""):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+novo+s[j:]
corta("; Instalador da","\n#define AppVer","""; Instalador da tradução PT-BR de Miraculous: Rise of the Sphinx
; Compilar: ISCC.exe Miraculous_PTBR.iss   (antes: ferramentas\\build.py, news_tex.py, placa_tex.py, cartazes_tex.py, falha_tex.py, injeta_tex.py e monta_instalador.py)
; Troca resources.assets (textos) e 4 pacotes de imagem (manchete do celular, placa da abertura, quadros das fases, tela de falha do Gamer). Originais em PTBR_Traducao\\original. Desinstalar devolve os originais.
""")
t('"WhiteDay-PTBR"','"Miraculous-PTBR"')
t("C52E9B14-0000-4D37-A8F1-46613020EDAA","9E3B6A51-0000-4F2C-8D71-3B0C5A9E14AA"); t("C52E9B14-3A7C-4D37-A8F1-46613020ED25","9E3B6A51-7D24-4F2C-8D71-3B0C5A9E1462")
t("WhiteDay_Traducao","Miraculous_Traducao")
corta("WelcomeLabel2=","BeveledLabel=","""WelcomeLabel2=Este assistente vai instalar em Miraculous: Rise of the Sphinx (versão Steam) a tradução para português do Brasil, feita a partir do francês, o idioma original da série.%n%nTextos: menus, falas, legendas das cenas, missões, tutoriais, quiz, biografias e figurinhas. Imagens: a manchete do celular, a placa da operação Paris Limpa, os quadros das fases, o cartaz do Sr. Pombo e as telas de falha do sistema e fim de jogo do Gamer.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel=É só abrir o jogo pela Steam. O português entra no lugar do inglês: se aparecer outro idioma, mude o idioma do jogo na Steam (Propriedades > Idioma) para inglês.%n%nAs vozes continuam em inglês ou francês, como você escolher nas opções.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
FinishedLabelNoIcons=É só abrir o jogo pela Steam. O português entra no lugar do inglês: se aparecer outro idioma, mude o idioma do jogo na Steam (Propriedades > Idioma) para inglês.%n%nAs vozes continuam em inglês ou francês, como você escolher nas opções.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
""")
corta('Source: "arquivos\\datas','Source: "imagens',"".join(f'Source: "arquivos\\{n}"; DestDir: "{{app}}\\{p.replace(chr(92)*2,chr(92)).rstrip(chr(92))}"; Flags: ignoreversion uninsneveruninstall overwritereadonly\n' for _,n,p,_ in N))
corta("  GAMEDIR =","  GUARDA =","  GAMEDIR = 'Miraculous';\n  GAMEEXE = 'MiraculousRiseOfTheSphinx.exe';\n  PASTA = '';\n\n"+"".join(f"  {k} = '{p.replace(chr(92)*2,chr(92))}{n}';\n  {k}_SHA = '{h(b)}';\n  {k}_SHA_PT = '{h('saida/'+n)}';\n" for k,n,p,b in N))
corta("            FileExists(AddBackslash(Dir) + PASTA + TEXTOS)","end;\n\nfunction SteamLibDir","            FileExists(AddBackslash(Dir) + PASTA + TEXTOS)"+"".join(f" and\n            FileExists(AddBackslash(Dir) + PASTA + {k})" for k in OUT)+";\n")
t("'Selecione o executável de White Day.'","'Selecione o executável de Miraculous: Rise of the Sphinx.'"); t("'White Day|'","'Miraculous|'")
corta("  Result := PodeGravar(G + GAMEEXE)","end;\n\n// guarda o original","  Result := PodeGravar(G + GAMEEXE) and PodeGravar(G + PASTA + TEXTOS)"+"".join(f" and PodeGravar(G + PASTA + {k})" for k in OUT)+";\n")
# guarda em subpastas: ForceDirectories da pasta do arquivo
t("(ForceDirectories(G + GUARDA) and CopyFile","(ForceDirectories(ExtractFileDir(G + GUARDA + N)) and CopyFile")
corta("  Result := Devolve1(G, TEXTOS","end;\n\nfunction PrepareToInstall","  Result := Devolve1(G, TEXTOS, TEXTOS_SHA, TEXTOS_SHA_PT, Sempre);\n"+"".join(f"  Result := Devolve1(G, {k}, {k}_SHA, {k}_SHA_PT, Sempre) and Result;\n" for k in OUT))
corta("  else if not Guarda1(G, EVENTOS","  if Ruim <> ''","".join(f"  else if not Guarda1(G, {k}, {k}_SHA, {k}_SHA_PT) then Ruim := {k}" + (";" if i == len(OUT)-1 else "") + "\n" for i,k in enumerate(OUT)))
t("(Sha(G + PASTA + TEXTOS) <> TEXTOS_SHA_PT) or (Sha(G + PASTA + EVENTOS) <> EVENTOS_SHA_PT) or (Sha(G + PASTA + FIMJOGO) <> FIMJOGO_SHA_PT)","(Sha(G + PASTA + TEXTOS) <> TEXTOS_SHA_PT)"+"".join(f" or (Sha(G + PASTA + {k}) <> {k}_SHA_PT)" for k in OUT))
t("  SetIniString('sha1', EVENTOS, EVENTOS_SHA_PT, G + MARCA);\n  SetIniString('sha1', FIMJOGO, FIMJOGO_SHA_PT, G + MARCA);","".join(f"  SetIniString('sha1', {k}, {k}_SHA_PT, G + MARCA);" + ("\n" if i < len(OUT)-1 else "") for i,k in enumerate(OUT)))
t("Ruim := TEXTOS\n","Ruim := TEXTOS\n")
s=s.replace('O arquivo "\' + Ruim + \'" não é','O arquivo "\' + ExtractFileName(Ruim) + \'" não é')
t("White Day","Miraculous")
assert not re.search(r"EVENTOS|FIMJOGO|datas|unity3d|WhiteDay|White Day|coreano",s),re.findall(r".*(?:EVENTOS|FIMJOGO|datas|unity3d|WhiteDay|coreano).*",s)
open('instalador/Miraculous_PTBR.iss','w',encoding='utf-8-sig').write(s)
open('instalador/LEIAME.txt','w',encoding='utf-8-sig').write("""MIRACULOUS: RISE OF THE SPHINX - TRADUÇÃO PT-BR v1.0
====================================================

Tradução PT-BR: Flash21
Apoie o tradutor (opcional): https://livepix.gg/flash21
Arquivos da tradução: https://github.com/Flash2021/Miraculous-PTBR

Jogo original: Miraculous: Rise of the Sphinx, da Magic Pockets /
GameMill Entertainment (versão Steam).

O QUE É INSTALADO
Textos em português: menus, opções, falas, legendas das cenas, missões,
conversas com os amigos, tutoriais, quiz do Gamer, biografias,
figurinhas, loja do Mestre Fu e mensagens de fim de jogo.
Imagens traduzidas: a manchete do celular ("LADYBUG SALVA PARIS DE
NOVO!"), a placa da abertura ("OPERAÇÃO PARIS LIMPA!"), os quadros das
fases ("SR. POMBO", "LOBIPAI", "AMEAÇA
SUBTERRÂNEA", "A ASCENSÃO DO SPHINX"), o cartaz do Sr. Pombo e as telas
"FALHA NO SISTEMA" e "FIM DE JOGO" da luta contra o Gamer, nas fontes
e cores originais, com os nomes usados no Brasil.
A tradução foi feita a partir do francês, o idioma original da série,
com o inglês só como apoio.

O português entra no lugar do inglês (o jogo usa o idioma escolhido na
Steam; deixe em inglês). As vozes não mudam e continuam em inglês ou francês, como
você escolher nas opções.

Continuam no original: o aviso legal e os logotipos da abertura,
o logotipo do jogo, as placas, os cartazes e as lojas do cenário de Paris
(que já são em francês), o nome DÉCIREBELLE no quadro da fase
e o que a Steam mostra fora
do jogo.

COMO INSTALAR
1. Feche o jogo.
2. Execute o instalador. Ele procura o jogo sozinho; confira o caminho
   do "MiraculousRiseOfTheSphinx.exe" (ou clique em Procurar e selecione
   o executável na pasta do jogo) e clique em Avançar.
3. Abra o jogo pela Steam. Se os textos estiverem em outro idioma,
   clique com o botão direito no jogo na Steam > Propriedades > Idioma
   e escolha inglês.

O instalador confere se os arquivos do jogo são da versão esperada
antes de mexer em qualquer coisa. Os seus jogos salvos não são tocados.

COMO DESINSTALAR
Painel de Controle > Programas > "Miraculous - Tradução PT-BR".
Os arquivos do jogo voltam a ser os originais.

SE A STEAM ATUALIZAR O JOGO
Se a Steam restaurar os arquivos, basta executar o instalador de novo.
Se ele disser que um arquivo não é da versão esperada, o jogo recebeu
uma atualização e a tradução precisa ser ajustada.
""")
print("ok")
