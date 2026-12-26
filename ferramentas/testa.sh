cd .; T=teste/jogo; AA=$T/MiraculousRiseOfTheSphinx_Data/StreamingAssets/aa/StandaloneWindows64
P1=$T/MiraculousRiseOfTheSphinx_Data/resources.assets; D="$(cygpath -w "$PWD/$T")"
BUNS="heavyassets_assets_tex_item_phonenews_00_00.tga.bundle default_assets_tex_opening_cinematic_props_01.bundle heavyassets_assets_tex_prop_activatorpicture_atlas.png.bundle heavyassets_assets_tex_vfx_cs_sq16_system_failure.png.bundle heavyassets_assets_tex_prop_activatorpicture_00_00.png.bundle heavyassets_assets_tex_vfx_cs_sq16_gameover.png.bundle"
BN=heavyassets_assets_tex_item_phonenews_00_00.tga.bundle; P2=$AA/$BN
for b in $BUNS; do [ -f $AA/$b ] || cp backup/bundles/$b $AA/$b; done
e1(){ if cmp -s $1 $2; then echo -n "orig "; elif cmp -s $1 $3; then echo -n "PT "; else echo -n "OUTRO "; fi; }
est(){ e1 $P1 backup/resources.assets saida/resources.assets; for b in $BUNS; do e1 $AA/$b backup/bundles/$b saida/$b; done; echo "| guardados: $(find $T/PTBR_Traducao/original -type f 2>/dev/null | wc -l)"; }
ins(){ MSYS_NO_PATHCONV=1 instalador/saida/teste.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART "/DIR=$D"; echo -n "$1 codigo $? -> "; est; }
des(){ MSYS_NO_PATHCONV=1 $T/PTBR_Traducao/unins000.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART; c=$?; sleep 3; echo -n "$1 codigo $c -> "; est; }
echo -n "inicio "; est
ins instala; ins reinstala; des desinstala
powershell -NoProfile -Command "\$f=[IO.File]::Open('$D\\MiraculousRiseOfTheSphinx_Data\\resources.assets','Open','Read','Read'); Start-Sleep 8; \$f.Close()" & sleep 2; ins "jogo aberto"; wait
printf x >> $P2; ins "versao diferente"; cp backup/bundles/$BN $P2; rm -rf $T/PTBR_Traducao
ins "instala de novo"; cp backup/resources.assets $P1; ins "Steam restaurou 1"; printf x >> $P1; des "desinstala com arquivo atualizado pela Steam"; cp backup/resources.assets $P1
echo -n "final "; est; find $T -type f
