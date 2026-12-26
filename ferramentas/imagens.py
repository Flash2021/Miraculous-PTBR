"""Grava as 6 imagens traduzidas (imagens/pt/*.png) nos pacotes originais de backup/bundles -> saida/ (usa injeta_tex.py).
Uso: python ferramentas/imagens.py [pasta dos png]   (padrão: imagens/pt)"""
import os, sys, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(P, 'imagens', 'pt')
IM = [('heavyassets_assets_tex_item_phonenews_00_00.tga.bundle', 'tex_item_PhoneNews_00_00'),
      ('default_assets_tex_opening_cinematic_props_01.bundle', 'tex_opening_cinematic_props_01_alb'),
      ('heavyassets_assets_tex_prop_activatorpicture_atlas.png.bundle', 'tex_prop_activatorPicture_atlas'),
      ('heavyassets_assets_tex_vfx_cs_sq16_system_failure.png.bundle', 'tex_vFX_cs_SQ16_system_failure'),
      ('heavyassets_assets_tex_prop_activatorpicture_00_00.png.bundle', 'tex_prop_activatorPicture_00_00'),
      ('heavyassets_assets_tex_vfx_cs_sq16_gameover.png.bundle', 'tex_vFX_cs_SQ16_gameover')]
os.makedirs(os.path.join(P, 'saida'), exist_ok=True)
for b, t in IM:
    subprocess.run([sys.executable, os.path.join(P, 'ferramentas', 'injeta_tex.py'), b, t, os.path.join(D, t + '.png')], check=True)
