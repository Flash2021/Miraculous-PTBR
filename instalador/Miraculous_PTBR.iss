; Instalador da tradução PT-BR de Miraculous: Rise of the Sphinx
; Compilar: ISCC.exe Miraculous_PTBR.iss   (antes: ferramentas\build.py, news_tex.py, placa_tex.py, cartazes_tex.py, falha_tex.py, injeta_tex.py e monta_instalador.py)
; Troca resources.assets (textos) e 4 pacotes de imagem (manchete do celular, placa da abertura, quadros das fases, tela de falha do Gamer). Originais em PTBR_Traducao\original. Desinstalar devolve os originais.

#define AppVer "1.0"
#define Repo "Miraculous-PTBR"

#ifdef Teste
  #define MeuId "{{9E3B6A51-0000-4F2C-8D71-3B0C5A9E14AA}"
#else
  #define MeuId "{{9E3B6A51-7D24-4F2C-8D71-3B0C5A9E1462}"
#endif

[Setup]
AppId={#MeuId}
AppName=Miraculous - Tradução PT-BR
AppVersion={#AppVer}
AppVerName=Miraculous - Tradução PT-BR {#AppVer}
AppPublisher=Flash21
DefaultDirName={code:GetGameDir}
AppendDefaultDirName=no
DirExistsWarning=no
DisableProgramGroupPage=yes
UsePreviousAppDir=no
DisableWelcomePage=no
DisableDirPage=yes
DisableReadyPage=no
UninstallFilesDir={app}\PTBR_Traducao
UninstallDisplayName=Miraculous - Tradução PT-BR
#ifdef Teste
PrivilegesRequired=lowest
#else
PrivilegesRequired=admin
#endif
WizardStyle=modern
WizardImageFile=imagens\wizard.bmp
WizardSmallImageFile=imagens\wizard_pequena.bmp
SetupIconFile=imagens\icone.ico
UninstallDisplayIcon={uninstallexe}
Compression=lzma2/max
SolidCompression=yes
LZMANumBlockThreads=4
OutputDir=saida
#ifdef Teste
OutputBaseFilename=teste
#else
OutputBaseFilename=Miraculous_Traducao_PTBR_v{#AppVer}
#endif
ShowLanguageDialog=no

[Languages]
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Messages]
WelcomeLabel2=Este assistente vai instalar em Miraculous: Rise of the Sphinx (versão Steam) a tradução para português do Brasil, feita a partir do francês, o idioma original da série.%n%nTextos: menus, falas, legendas das cenas, missões, tutoriais, quiz, biografias e figurinhas. Imagens: a manchete do celular, a placa da operação Paris Limpa, os quadros das fases, o cartaz do Sr. Pombo e as telas de falha do sistema e fim de jogo do Gamer.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel=É só abrir o jogo pela Steam. O português entra no lugar do inglês: se aparecer outro idioma, mude o idioma do jogo na Steam (Propriedades > Idioma) para inglês.%n%nAs vozes continuam em inglês ou francês, como você escolher nas opções.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
FinishedLabelNoIcons=É só abrir o jogo pela Steam. O português entra no lugar do inglês: se aparecer outro idioma, mude o idioma do jogo na Steam (Propriedades > Idioma) para inglês.%n%nAs vozes continuam em inglês ou francês, como você escolher nas opções.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
BeveledLabel=Tradução PT-BR: Flash21

[Files]
Source: "arquivos\resources.assets"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\heavyassets_assets_tex_item_phonenews_00_00.tga.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\default_assets_tex_opening_cinematic_props_01.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\heavyassets_assets_tex_prop_activatorpicture_atlas.png.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\heavyassets_assets_tex_vfx_cs_sq16_system_failure.png.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\heavyassets_assets_tex_prop_activatorpicture_00_00.png.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "arquivos\heavyassets_assets_tex_vfx_cs_sq16_gameover.png.bundle"; DestDir: "{app}\MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64"; Flags: ignoreversion uninsneveruninstall overwritereadonly
Source: "imagens\creditos.bmp"; DestDir: "{tmp}"; Flags: dontcopy
Source: "LEIAME.txt"; DestDir: "{app}\PTBR_Traducao"; Flags: ignoreversion isreadme

[UninstallDelete]
Type: filesandordirs; Name: "{app}\PTBR_Traducao"

[Code]
const
  GAMEDIR = 'Miraculous';
  GAMEEXE = 'MiraculousRiseOfTheSphinx.exe';
  PASTA = '';

  TEXTOS = 'MiraculousRiseOfTheSphinx_Data\resources.assets';
  TEXTOS_SHA = 'a283364b332e6ac25950edf78faed1f268cae924';
  TEXTOS_SHA_PT = 'cb7f008d877b8c10fb1c82382631d1535f4b3100';
  NOTICIA = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\heavyassets_assets_tex_item_phonenews_00_00.tga.bundle';
  NOTICIA_SHA = '4dd6e65f59935db9dfa9819569c0e0b7a66a97d5';
  NOTICIA_SHA_PT = 'c40c569c9668f51d665f9a0230d549e82ec79ba1';
  PLACA = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\default_assets_tex_opening_cinematic_props_01.bundle';
  PLACA_SHA = 'e35fad0cc650e572aaede578349490538121cee5';
  PLACA_SHA_PT = '1a951fe576a598b12d9fd82a040f341df51a13a0';
  QUADROS = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\heavyassets_assets_tex_prop_activatorpicture_atlas.png.bundle';
  QUADROS_SHA = 'f4a9596d375292ffbe5c08cb8ab6b67d35bc4ab2';
  QUADROS_SHA_PT = '8c60a9003a79eb66416afa059e52193cf5257d64';
  FALHA = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\heavyassets_assets_tex_vfx_cs_sq16_system_failure.png.bundle';
  FALHA_SHA = 'daa476e85580ae3bac0b6b1a2b5192c07aebdfdd';
  FALHA_SHA_PT = 'a32d67afe8fed079e5fa714a951c44058cd0fdec';
  POMBO = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\heavyassets_assets_tex_prop_activatorpicture_00_00.png.bundle';
  POMBO_SHA = '89549980f3787fb4586815daaf9467e9ffd0a736';
  POMBO_SHA_PT = '00021be885b6a040c9559c1da6bb04510981f768';
  GAMEOVER = 'MiraculousRiseOfTheSphinx_Data\StreamingAssets\aa\StandaloneWindows64\heavyassets_assets_tex_vfx_cs_sq16_gameover.png.bundle';
  GAMEOVER_SHA = 'd2aa1f49db1e05fd88500eeb493e2c99c723b93f';
  GAMEOVER_SHA_PT = '086fa41158e93ca923052e3c4f5b6fa0ab835064';
  GUARDA = 'PTBR_Traducao\original\';
  MARCA = 'PTBR_Traducao\instalado.ini';

var
  ExePage: TInputFileWizardPage;
  StatusLabel: TNewStaticText;
  Mexeu, Pronto: Boolean;

function JogoEm(Dir: String): Boolean;
begin
  Result := FileExists(AddBackslash(Dir) + GAMEEXE) and
            FileExists(AddBackslash(Dir) + PASTA + TEXTOS) and
            FileExists(AddBackslash(Dir) + PASTA + NOTICIA) and
            FileExists(AddBackslash(Dir) + PASTA + PLACA) and
            FileExists(AddBackslash(Dir) + PASTA + QUADROS) and
            FileExists(AddBackslash(Dir) + PASTA + FALHA) and
            FileExists(AddBackslash(Dir) + PASTA + POMBO) and
            FileExists(AddBackslash(Dir) + PASTA + GAMEOVER);
end;

function SteamLibDir(Lib: String): String;
begin
  Result := AddBackslash(Lib) + 'steamapps\common\' + GAMEDIR;
end;

// procura nas bibliotecas da Steam e em caminhos comuns de todas as unidades
function BuscaJogo: String;
var
  Steam, Line, P: String;
  Lines: TArrayOfString;
  I, A, B: Integer;
  L: Char;
begin
  Result := '';
  if not RegQueryStringValue(HKCU, 'Software\Valve\Steam', 'SteamPath', Steam) then
    if not RegQueryStringValue(HKLM, 'SOFTWARE\WOW6432Node\Valve\Steam', 'InstallPath', Steam) then
      Steam := '';
  StringChangeEx(Steam, '/', '\', True);
  if (Steam <> '') and JogoEm(SteamLibDir(Steam)) then begin
    Result := SteamLibDir(Steam); exit;
  end;
  if (Steam <> '') and LoadStringsFromFile(AddBackslash(Steam) + 'steamapps\libraryfolders.vdf', Lines) then
    for I := 0 to GetArrayLength(Lines) - 1 do begin
      Line := Trim(Lines[I]);
      if Pos('"path"', Line) = 1 then begin
        P := Copy(Line, 7, Length(Line));
        A := Pos('"', P);
        if A > 0 then begin
          P := Copy(P, A + 1, Length(P));
          B := Pos('"', P);
          if B > 0 then begin
            P := Copy(P, 1, B - 1);
            StringChangeEx(P, '\\', '\', True);
            if JogoEm(SteamLibDir(P)) then begin
              Result := SteamLibDir(P); exit;
            end;
          end;
        end;
      end;
    end;
  for I := Ord('C') to Ord('Z') do begin
    L := Chr(I);
    if not DirExists(L + ':\') then continue;
    if JogoEm(SteamLibDir(L + ':\Program Files (x86)\Steam')) then Result := SteamLibDir(L + ':\Program Files (x86)\Steam')
    else if JogoEm(SteamLibDir(L + ':\Program Files\Steam')) then Result := SteamLibDir(L + ':\Program Files\Steam')
    else if JogoEm(SteamLibDir(L + ':\SteamLibrary')) then Result := SteamLibDir(L + ':\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Steam')) then Result := SteamLibDir(L + ':\Steam')
    else if JogoEm(SteamLibDir(L + ':\Games\SteamLibrary')) then Result := SteamLibDir(L + ':\Games\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Games\Steam')) then Result := SteamLibDir(L + ':\Games\Steam')
    else if JogoEm(SteamLibDir(L + ':\Jogos\SteamLibrary')) then Result := SteamLibDir(L + ':\Jogos\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Jogos\Steam')) then Result := SteamLibDir(L + ':\Jogos\Steam');
    if Result <> '' then exit;
  end;
end;

function GetGameDir(Param: String): String;
begin
  Result := BuscaJogo;
  if Result = '' then Result := ExpandConstant('{commonpf32}\Steam\steamapps\common\') + GAMEDIR;
end;

procedure AtualizaStatus(Achou: Boolean);
begin
  if Achou then
    StatusLabel.Caption := 'Jogo encontrado automaticamente. Confira o caminho acima e clique em Avançar.'
  else
    StatusLabel.Caption := 'Não encontrei o jogo automaticamente. Clique em Procurar e selecione o "' + GAMEEXE + '".';
end;

procedure BuscaClick(Sender: TObject);
var
  D: String;
begin
  StatusLabel.Caption := 'Procurando...';
  D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

procedure FaixaCreditos(Pagina: TNewNotebookPage; Texto: TNewStaticText);
var
  Img: TBitmapImage;
begin
  Img := TBitmapImage.Create(WizardForm);
  Img.Parent := Pagina;
  Img.Stretch := True;
  Img.Left := Texto.Left;
  Img.Width := Texto.Width;
  Img.Height := Img.Width * 120 div 760;
  Img.Top := Pagina.Height - Img.Height - ScaleY(14);
  Img.Bitmap.LoadFromFile(ExpandConstant('{tmp}\creditos.bmp'));
  if Texto.Top + Texto.Height > Img.Top - ScaleY(6) then
    Texto.Height := Img.Top - ScaleY(6) - Texto.Top;
end;

procedure AbreApoio(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://livepix.gg/flash21', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

procedure AbreRepo(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://github.com/Flash2021/{#Repo}', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

function CriaLink(Y: Integer; Texto: String): TNewStaticText;
begin
  Result := TNewStaticText.Create(WizardForm);
  Result.Parent := WizardForm.FinishedPage;
  Result.Left := WizardForm.FinishedLabel.Left;
  Result.Top := Y;
  Result.Caption := Texto;
  Result.Font.Color := clBlue;
  Result.Font.Style := [fsUnderline];
  Result.Cursor := crHand;
end;

procedure LinksApoio;
var
  Y: Integer;
  L: TNewStaticText;
begin
  { logo acima da faixa de créditos (mesma conta de FaixaCreditos) }
  Y := WizardForm.FinishedPage.Height - (WizardForm.FinishedLabel.Width * 120 div 760) - ScaleY(14) - ScaleY(8) - ScaleY(34);
  L := CriaLink(Y, 'Apoie o tradutor (opcional): livepix.gg/flash21');
  L.OnClick := @AbreApoio;
  L := CriaLink(Y + ScaleY(17), 'Arquivos da tradução no GitHub');
  L.OnClick := @AbreRepo;
  if WizardForm.FinishedLabel.Top + WizardForm.FinishedLabel.Height > Y - ScaleY(6) then
    WizardForm.FinishedLabel.Height := Y - ScaleY(6) - WizardForm.FinishedLabel.Top;
end;

procedure InitializeWizard;
var
  D: String;
  Btn: TNewButton;
begin
  ExtractTemporaryFile('creditos.bmp');
  FaixaCreditos(WizardForm.WelcomePage, WizardForm.WelcomeLabel2);
  FaixaCreditos(WizardForm.FinishedPage, WizardForm.FinishedLabel);
  LinksApoio;
  WizardForm.BeveledLabel.Font.Color := $8C3A22;
  WizardForm.BeveledLabel.Font.Style := [fsBold];
  ExePage := CreateInputFilePage(wpWelcome, 'Localizar o jogo',
    'Selecione o executável de Miraculous: Rise of the Sphinx.',
    'Selecione o arquivo "' + GAMEEXE + '" que fica na pasta do jogo.' + #13#10 +
    'Na Steam: clique com o botão direito no jogo > Gerenciar > Ver arquivos locais.');
  ExePage.Add('Executável do jogo:', 'Miraculous|' + GAMEEXE + '|Executáveis (*.exe)|*.exe', '.exe');
  Btn := TNewButton.Create(ExePage);
  Btn.Parent := ExePage.Surface;
  Btn.Caption := 'Busca automática';
  Btn.Width := ScaleX(140);
  Btn.Height := WizardForm.NextButton.Height;
  Btn.Top := ExePage.Edits[0].Top + ExePage.Edits[0].Height + ScaleY(12);
  Btn.Left := 0;
  Btn.OnClick := @BuscaClick;
  StatusLabel := TNewStaticText.Create(ExePage);
  StatusLabel.Parent := ExePage.Surface;
  StatusLabel.Top := Btn.Top + Btn.Height + ScaleY(10);
  StatusLabel.Left := 0;
  StatusLabel.Width := ExePage.SurfaceWidth;
  StatusLabel.AutoSize := False;
  StatusLabel.WordWrap := True;
  StatusLabel.Height := ScaleY(40);
  D := WizardForm.DirEdit.Text;          // /DIR= da linha de comando, ou o padrão (busca automática)
  if not JogoEm(D) then D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  Exe: String;
begin
  Result := True;
  if CurPageID = ExePage.ID then begin
    Exe := Trim(ExePage.Values[0]);
    if (Exe = '') or not FileExists(Exe) then begin
      MsgBox('Selecione o arquivo "' + GAMEEXE + '".', mbError, MB_OK);
      Result := False;
    end else if CompareText(ExtractFileName(Exe), GAMEEXE) <> 0 then begin
      MsgBox('O arquivo escolhido não é o "' + GAMEEXE + '".' + #13#10 +
             'Selecione o executável que fica na pasta do jogo.', mbError, MB_OK);
      Result := False;
    end else if not JogoEm(ExtractFileDir(Exe)) then begin
      MsgBox('Não encontrei os arquivos de texto do jogo na pasta do executável escolhido.', mbError, MB_OK);
      Result := False;
    end else
      WizardForm.DirEdit.Text := ExtractFileDir(Exe);
  end;
end;

function Sha(F: String): String;
begin
  Result := '?';
  try
    if FileExists(F) then Result := Lowercase(GetSHA1OfFile(F));
  except
    Result := '?';
  end;
end;

function PodeGravar(F: String): Boolean;
var
  D: TFileStream;
begin
  Result := False;
  try
    D := TFileStream.Create(F, fmOpenReadWrite or fmShareExclusive);
    D.Free;
    Result := True;
  except
    Log('PodeGravar: ' + F + ': ' + GetExceptionMessage);
  end;
end;

function JogoFechado(G: String): Boolean;
begin
  Result := PodeGravar(G + GAMEEXE) and PodeGravar(G + PASTA + TEXTOS) and PodeGravar(G + PASTA + NOTICIA) and PodeGravar(G + PASTA + PLACA) and PodeGravar(G + PASTA + QUADROS) and PodeGravar(G + PASTA + FALHA) and PodeGravar(G + PASTA + POMBO) and PodeGravar(G + PASTA + GAMEOVER);
end;

// guarda o original; aceita: arquivo original, ou tradução já instalada com o original guardado
function Guarda1(G, N, ShaOrig, ShaPT: String): Boolean;
var
  S: String;
begin
  S := Sha(G + PASTA + N);
  if S = ShaOrig then
    Result := (Sha(G + GUARDA + N) = ShaOrig) or
              (ForceDirectories(ExtractFileDir(G + GUARDA + N)) and CopyFile(G + PASTA + N, G + GUARDA + N, False) and (Sha(G + GUARDA + N) = ShaOrig))
  else
    Result := (Sha(G + GUARDA + N) = ShaOrig) and ((S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)));
end;

// só devolve por cima de arquivo que é da tradução; um arquivo trocado por atualização da Steam fica como está
function Devolve1(G, N, ShaOrig, ShaPT: String; Sempre: Boolean): Boolean;
var
  S: String;
begin
  Result := True;
  S := Sha(G + PASTA + N);
  if S = ShaOrig then exit;
  if Sempre or (S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)) then
    Result := (Sha(G + GUARDA + N) = ShaOrig) and CopyFile(G + GUARDA + N, G + PASTA + N, False) and (Sha(G + PASTA + N) = ShaOrig);
end;

function DevolveTudo(G: String; Sempre: Boolean): Boolean;
begin
  Result := Devolve1(G, TEXTOS, TEXTOS_SHA, TEXTOS_SHA_PT, Sempre);
  Result := Devolve1(G, NOTICIA, NOTICIA_SHA, NOTICIA_SHA_PT, Sempre) and Result;
  Result := Devolve1(G, PLACA, PLACA_SHA, PLACA_SHA_PT, Sempre) and Result;
  Result := Devolve1(G, QUADROS, QUADROS_SHA, QUADROS_SHA_PT, Sempre) and Result;
  Result := Devolve1(G, FALHA, FALHA_SHA, FALHA_SHA_PT, Sempre) and Result;
  Result := Devolve1(G, POMBO, POMBO_SHA, POMBO_SHA_PT, Sempre) and Result;
  Result := Devolve1(G, GAMEOVER, GAMEOVER_SHA, GAMEOVER_SHA_PT, Sempre) and Result;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  G, Ruim: String;
begin
  Result := '';
  G := AddBackslash(WizardDirValue);
  if not JogoFechado(G) then begin
    Result := 'Não consegui abrir os arquivos do jogo para gravar. Feche o jogo e tente de novo. Nada foi alterado.';
    exit;
  end;
  Ruim := '';
  if not Guarda1(G, TEXTOS, TEXTOS_SHA, TEXTOS_SHA_PT) then Ruim := TEXTOS
  else if not Guarda1(G, NOTICIA, NOTICIA_SHA, NOTICIA_SHA_PT) then Ruim := NOTICIA
  else if not Guarda1(G, PLACA, PLACA_SHA, PLACA_SHA_PT) then Ruim := PLACA
  else if not Guarda1(G, QUADROS, QUADROS_SHA, QUADROS_SHA_PT) then Ruim := QUADROS
  else if not Guarda1(G, FALHA, FALHA_SHA, FALHA_SHA_PT) then Ruim := FALHA
  else if not Guarda1(G, POMBO, POMBO_SHA, POMBO_SHA_PT) then Ruim := POMBO
  else if not Guarda1(G, GAMEOVER, GAMEOVER_SHA, GAMEOVER_SHA_PT) then Ruim := GAMEOVER;
  if Ruim <> '' then begin
    Result := 'O arquivo "' + ExtractFileName(Ruim) + '" não é da versão para a qual a tradução foi feita' +
              ' (o jogo pode ter sido atualizado ou ter outra modificação), ou falta espaço em disco.' + #13#10#13#10 +
              'Nada foi alterado. Na Steam, use "Verificar integridade dos arquivos" e execute o instalador de novo.' +
              ' Se o erro continuar, o jogo foi atualizado e a tradução precisa ser ajustada.';
    exit;
  end;
  Mexeu := True;
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  G: String;
begin
  if CurStep <> ssPostInstall then exit;
  G := ExpandConstant('{app}\');
  if (Sha(G + PASTA + TEXTOS) <> TEXTOS_SHA_PT) or (Sha(G + PASTA + NOTICIA) <> NOTICIA_SHA_PT) or (Sha(G + PASTA + PLACA) <> PLACA_SHA_PT) or (Sha(G + PASTA + QUADROS) <> QUADROS_SHA_PT) or (Sha(G + PASTA + FALHA) <> FALHA_SHA_PT) or (Sha(G + PASTA + POMBO) <> POMBO_SHA_PT) or (Sha(G + PASTA + GAMEOVER) <> GAMEOVER_SHA_PT) then begin
    DevolveTudo(G, True);
    SuppressibleMsgBox('A tradução não foi gravada corretamente, e os textos do jogo voltaram ao original. Execute o instalador de novo.', mbError, MB_OK, IDOK);
    exit;
  end;
  SetIniString('sha1', TEXTOS, TEXTOS_SHA_PT, G + MARCA);
  SetIniString('sha1', NOTICIA, NOTICIA_SHA_PT, G + MARCA);
  SetIniString('sha1', PLACA, PLACA_SHA_PT, G + MARCA);
  SetIniString('sha1', QUADROS, QUADROS_SHA_PT, G + MARCA);
  SetIniString('sha1', FALHA, FALHA_SHA_PT, G + MARCA);
  SetIniString('sha1', POMBO, POMBO_SHA_PT, G + MARCA);
  SetIniString('sha1', GAMEOVER, GAMEOVER_SHA_PT, G + MARCA);
  Pronto := True;
end;

// a caixa do LEIAME cobria a faixa de créditos
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpFinished then WizardForm.RunList.Height := ScaleY(24);
end;

// instalação cancelada ou interrompida no meio: volta ao original (se já havia tradução instalada, ela fica)
procedure DeinitializeSetup;
var
  G: String;
begin
  if not Mexeu or Pronto then exit;
  G := AddBackslash(WizardDirValue);
  if not FileExists(G + MARCA) then DevolveTudo(G, True);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  G: String;
begin
  if CurUninstallStep <> usUninstall then exit;
  G := ExpandConstant('{app}\');
  while not (JogoFechado(G) and DevolveTudo(G, False)) do
    if SuppressibleMsgBox('Não foi possível restaurar os arquivos do jogo (talvez ele esteja aberto).' + #13#10#13#10 +
              'Feche o jogo e clique em OK para tentar de novo.', mbError, MB_OKCANCEL, IDCANCEL) <> IDOK then Abort;
end;
